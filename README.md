# Home Assistant Community App: UniFi OS Server

[![GitHub Release][releases-shield]][releases]
![Project Stage][project-stage-shield]
[![License][license-shield]](LICENSE.md)

[![GitHub Actions][github-actions-shield]][github-actions]
![Project Maintenance][maintenance-shield]
[![GitHub Activity][commits-shield]][commits]

UniFi OS Server lets you manage your UniFi network using a web browser,
right from Home Assistant.

![UniFi OS Server console](images/screenshot.jpg)

_Screenshot: Ubiquiti, from [ui.com](https://blog.ui.com/article/introducing-unifi-os-server)._

To install this app, add this repository to Home Assistant:

[![Add this repository to Home Assistant](https://my.home-assistant.io/badges/supervisor_add_addon_repository.svg)](https://my.home-assistant.io/redirect/supervisor_add_addon_repository/?repository_url=https%3A%2F%2Fgithub.com%2Ftimlaing%2Fapp-unifi)

## About

This app runs Ubiquiti's UniFi OS Server, including the UniFi Network
application, on your Home Assistant system. It installs UniFi OS Server with
Ubiquiti's official, unmodified installer, and the web interface opens inside
Home Assistant.

Earlier versions of this app ran the standalone UniFi Network Application.
This version replaces it in place: on its first start it upgrades your
existing UniFi data, installs UniFi OS Server, and Ubiquiti's setup wizard
imports your Network configuration.

**Important:** this update cannot be undone without restoring a Home Assistant
backup of the app made before the update. Make that backup first, and if you
use a local UniFi account, export a `.unf` backup from the current UniFi
Network Application before updating. Home Assistant does not install this
update automatically. Read the [documentation][docs] before updating.

[:books: Read the full app documentation][docs]

## Ownership and acknowledgements

This repository is maintained by [Tim Laing][maintainer]. It was forked from
the original [hassio-addons/app-unifi][upstream] project, whose setup and early
maintenance were by [Franck Nijhof (Frenck)][frenck]. Thank you to Frenck and
the Home Assistant community contributors for the original app.

The original upstream add-on is deprecated and will no longer be updated. This
fork continues it with UniFi OS Server, an automatic migration from the final
upstream version, and a one-time retirement of the old add-on.

## Support

Got questions?

You have several options to get them answered:

- The [Home Assistant Community Apps Discord chat server][discord] for app
  support and feature requests.
- The [Home Assistant Discord chat server][discord-ha] for general Home
  Assistant discussions and questions.
- The Home Assistant [Community Forum][forum].
- Join the [Reddit subreddit][reddit] in [/r/homeassistant][reddit]

You could also [open an issue here][issue] on GitHub.

## Contributing

This is an active open-source project. We are always open to people who want to
use the code or contribute to it.

We have set up a separate document containing our
[contribution guidelines](.github/CONTRIBUTING.md).

Thank you for being involved! :heart_eyes:

## Authors & contributors

The original setup of this repository was by [Franck Nijhof][frenck] in the
[hassio-addons][upstream] repository. This fork is maintained by
[Tim Laing][maintainer].

For a full list of all authors and contributors,
check [the contributor's page][contributors].

## License

MIT License

Copyright (c) 2018-2026 Franck Nijhof

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

[commits-shield]: https://img.shields.io/github/commit-activity/y/timlaing/app-unifi.svg
[commits]: https://github.com/timlaing/app-unifi/commits/main
[contributors]: https://github.com/timlaing/app-unifi/graphs/contributors
[discord-ha]: https://discord.gg/c5DvZ4e
[discord]: https://discord.me/hassioaddons
[docs]: https://github.com/timlaing/app-unifi/blob/main/unifi/DOCS.md
[forum]: https://community.home-assistant.io/t/home-assistant-community-add-on-unifi-controller/56297
[frenck]: https://github.com/frenck
[github-actions-shield]: https://github.com/timlaing/app-unifi/actions/workflows/ci.yaml/badge.svg
[github-actions]: https://github.com/timlaing/app-unifi/actions
[issue]: https://github.com/timlaing/app-unifi/issues
[license-shield]: https://img.shields.io/github/license/timlaing/app-unifi.svg
[maintainer]: https://github.com/timlaing
[maintenance-shield]: https://img.shields.io/maintenance/yes/2026.svg
[project-stage-shield]: https://img.shields.io/badge/project%20stage-production%20ready-brightgreen.svg
[reddit]: https://reddit.com/r/homeassistant
[releases-shield]: https://img.shields.io/github/release/timlaing/app-unifi.svg
[releases]: https://github.com/timlaing/app-unifi/releases
[upstream]: https://github.com/hassio-addons/app-unifi
