# Home Assistant Community App: UniFi OS Server

This app runs Ubiquiti's UniFi OS Server, which includes the UniFi Network
application, so you can manage your UniFi network from a web browser and from
Home Assistant.

![UniFi OS Server Network console](https://raw.githubusercontent.com/timlaing/app-unifi/main/images/screenshot.jpg)

It replaces the standalone UniFi Network Application. Updating this app — or
migrating from the old add-on — keeps your existing Network configuration:
Ubiquiti's setup wizard imports it on first setup.

> [!IMPORTANT]
>
> - **Migrating from the legacy UniFi Network Application? Stop it before
>   starting this app.** Both apps publish the same host ports by default, so
>   Home Assistant refuses to start this app while the legacy app is running.
>   Stopping it does not delete its data; this app takes it over on first
>   start, and the legacy app is uninstalled automatically once setup
>   completes.
> - **Back up this app before updating.** An update to UniFi OS Server cannot
>   be undone except by restoring a backup made before it. If you sign in to
>   UniFi with a local account, also download a `.unf` backup from the current
>   UniFi Network Application first.
> - **Check the requirements first:** Home Assistant OS or a Supervised
>   installation (cgroup v2, enforcing AppArmor, `/dev/net/tun`), 64-bit
>   (`aarch64`/`amd64`), at least 4 GB RAM (8 GB preferred) and 25 GB free
>   disk space — UniFi OS needs much more than the previous app. Internet
>   access is needed during setup.

The console opens inside Home Assistant (ingress) over HTTPS, or directly at
`https://<your Home Assistant host>:11443` (the previous port `8443` keeps
working). See the full documentation below for installation, migration,
configuration, ports, backups and troubleshooting.

- [Documentation](https://github.com/timlaing/app-unifi/blob/main/unifi/DOCS.md)
- [Releases](https://github.com/timlaing/app-unifi/releases)
- [Support](https://github.com/timlaing/app-unifi/issues)

MIT license. Maintained by [Tim Laing](https://github.com/timlaing), forked
from the original [hassio-addons/app-unifi](https://github.com/hassio-addons/app-unifi)
project by [Franck Nijhof (Frenck)](https://github.com/frenck).
