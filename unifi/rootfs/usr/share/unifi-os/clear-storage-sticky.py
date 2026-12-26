"""Clear sticky bits on vendor-created directories in nested Podman storage.

Home Assistant Supervisor deletes app data without CAP_FOWNER over the mapped
UIDs used by UniFi OS Server's rootless runtime. A sticky directory owned by a
mapped UID (for example /run/lock/subsys in an overlay diff, or the nested
PostgreSQL log volume) then makes unlinking another UID's entries fail with
EPERM. Clearing only the sticky bit leaves every owner, mode and file intact.

Walk with directory descriptors and O_NOFOLLOW so UID 1001 cannot redirect the
root-owned cleanup through a symlink swap.
"""

import errno
import os
from pathlib import Path
import stat
import sys

DEFAULT_ROOT = Path("/home/uosserver/.local/share/containers/storage")
MAX_DEPTH = 32
MAX_DIRECTORIES = 200_000


def clear_sticky(root):
    info = os.lstat(root)
    if not stat.S_ISDIR(info.st_mode):
        raise RuntimeError("storage root is not a directory")

    cleared = 0
    failures = []
    visited = 0

    def walk(fd, depth):
        nonlocal cleared, visited
        visited += 1
        if visited > MAX_DIRECTORIES:
            failures.append("directory limit reached")
            return
        mode = stat.S_IMODE(os.fstat(fd).st_mode)
        if mode & stat.S_ISVTX:
            try:
                os.fchmod(fd, mode & ~stat.S_ISVTX)
                cleared += 1
            except OSError as error:
                failures.append(f"chmod {os.strerror(error.errno)}")
        if depth >= MAX_DEPTH:
            return
        with os.scandir(fd) as entries:
            for entry in entries:
                try:
                    child = os.open(
                        entry.name,
                        os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW | os.O_CLOEXEC,
                        dir_fd=fd,
                    )
                except OSError as error:
                    if error.errno in (
                        errno.ENOTDIR,
                        errno.ELOOP,
                        errno.EACCES,
                        errno.EPERM,
                        errno.ENOENT,
                    ):
                        continue
                    failures.append(f"open {os.strerror(error.errno)}")
                    continue
                try:
                    walk(child, depth + 1)
                finally:
                    os.close(child)

    root_fd = os.open(root, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW | os.O_CLOEXEC)
    try:
        walk(root_fd, 0)
    finally:
        os.close(root_fd)
    return cleared, failures


def main(argv):
    if len(argv) > 2:
        print("Usage: clear-storage-sticky.py [root]", file=sys.stderr)
        return 2
    root = argv[1] if len(argv) == 2 else str(DEFAULT_ROOT)
    try:
        cleared, failures = clear_sticky(root)
    except (OSError, RuntimeError) as error:
        print(f"Sticky-bit cleanup could not open {root}: {error}", file=sys.stderr)
        return 1
    if cleared:
        print(f"Cleared the sticky bit on {cleared} nested storage directories.")
    for failure in sorted(set(failures)):
        print(f"WARNING: sticky-bit cleanup incomplete: {failure}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
