"""Clear sticky bits on vendor-created directories in nested Podman storage.

Home Assistant Supervisor deletes app data without CAP_FOWNER over the mapped
UIDs used by UniFi OS Server's rootless runtime. A sticky directory owned by a
mapped UID (for example /run/lock/subsys in an overlay diff, or the nested
PostgreSQL log volume) then makes unlinking another UID's entries fail with
EPERM. Clearing only the sticky bit leaves every owner, mode and file intact.

The trusted, root-owned /var/lib/unifi-os-app/uos directory anchors the walk:
each component of the storage path and every child directory is opened with
O_NOFOLLOW relative to its parent descriptor, so UID 1001 cannot redirect this
root process through a symlink.
"""

import errno
import os
from pathlib import Path
import stat
import sys

BASE = Path("/var/lib/unifi-os-app/uos")
COMPONENTS = ("home", ".local", "share", "containers", "storage")
MAX_DEPTH = 32
MAX_DIRECTORIES = 200_000
IGNORED_OPEN_ERRORS = (
    errno.ENOTDIR,
    errno.ELOOP,
    errno.EACCES,
    errno.EPERM,
    errno.ENOENT,
)
OPEN_FLAGS = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW | os.O_CLOEXEC


def open_anchored(base, components):
    """Open the storage root component by component, refusing symlinks."""
    fd = os.open(base, OPEN_FLAGS)
    try:
        for name in components:
            child = os.open(name, OPEN_FLAGS, dir_fd=fd)
            os.close(fd)
            fd = child
        return fd
    except BaseException:
        os.close(fd)
        raise


def clear_sticky_dir(fd):
    """Clear the sticky bit on one directory fd; return (cleared, error)."""
    mode = stat.S_IMODE(os.fstat(fd).st_mode)
    if not mode & stat.S_ISVTX:
        return False, None
    try:
        os.fchmod(fd, mode & ~stat.S_ISVTX)
    except OSError as error:
        return False, f"chmod {os.strerror(error.errno)}"
    return True, None


def try_open_child(fd, name, failures):
    try:
        return os.open(name, OPEN_FLAGS, dir_fd=fd)
    except OSError as error:
        if error.errno not in IGNORED_OPEN_ERRORS:
            failures.add(f"open {os.strerror(error.errno)}")
        return None


def walk(fd, depth, state):
    state["visited"] += 1
    if state["visited"] > MAX_DIRECTORIES:
        state["failures"].add("directory limit reached")
        return
    cleared, error = clear_sticky_dir(fd)
    if cleared:
        state["cleared"] += 1
    if error:
        state["failures"].add(error)
    if depth >= MAX_DEPTH:
        return
    with os.scandir(fd) as entries:
        for name in (entry.name for entry in entries):
            child = try_open_child(fd, name, state["failures"])
            if child is None:
                continue
            try:
                walk(child, depth + 1, state)
            finally:
                os.close(child)


def clear_sticky(base=BASE, components=COMPONENTS):
    state = {"cleared": 0, "visited": 0, "failures": set()}
    try:
        fd = open_anchored(base, components)
    except OSError as error:
        if error.errno == errno.ENOENT:
            return 0, []
        raise
    try:
        walk(fd, 0, state)
    finally:
        os.close(fd)
    return state["cleared"], sorted(state["failures"])


def main():
    try:
        cleared, failures = clear_sticky()
    except OSError as error:
        print(f"Sticky-bit cleanup could not open storage: {error}", file=sys.stderr)
        return 1
    if cleared:
        print(f"Cleared the sticky bit on {cleared} nested storage directories.")
    for failure in failures:
        print(f"WARNING: sticky-bit cleanup incomplete: {failure}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
