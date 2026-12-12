# Home Assistant Community App: UniFi OS Server

[![Build Status][github-actions-shield]][github-actions]
[![GitHub stars][stars-shield]][stargazers]
[![GitHub issues][issues-shield]][issue]
[![GitHub license][license-shield]](LICENSE.md)
[![GitHub Release][releases-shield]][releases]
![Project Stage][project-stage-shield]
![Project Maintenance][maintenance-shield]
[![GitHub Activity][commits-shield]][commits]

[![Lines of Code][sonar-ncloc-shield]][sonar]
[![Duplicated Lines][sonar-duplication-shield]][sonar]
[![Technical Debt][sonar-debt-shield]][sonar]

[![Vulnerabilities][sonar-vulnerabilities-shield]][sonar]
[![Security Rating][sonar-security-shield]][sonar]
[![Maintainability Rating][sonar-maintainability-shield]][sonar]
[![Reliability Rating][sonar-reliability-shield]][sonar]
[![Quality Gate Status][sonar-shield]][sonar]
[![Code Smells][sonar-smells-shield]][sonar]
[![Bugs][sonar-bugs-shield]][sonar]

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

Got questions or found a problem? [Open an issue here][issue] on GitHub.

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

## Project policies

- [Contributing guide](.github/CONTRIBUTING.md)
- [Security policy](.github/SECURITY.md)
- [Code of conduct](.github/CODE_OF_CONDUCT.md)

## License

MIT — see [LICENSE.md](LICENSE.md).

[commits-shield]: https://img.shields.io/github/commit-activity/y/timlaing/app-unifi.svg
[commits]: https://github.com/timlaing/app-unifi/commits/main
[contributors]: https://github.com/timlaing/app-unifi/graphs/contributors
[docs]: https://github.com/timlaing/app-unifi/blob/main/unifi/DOCS.md
[frenck]: https://github.com/frenck
[github-actions-shield]: https://github.com/timlaing/app-unifi/actions/workflows/ci.yaml/badge.svg
[github-actions]: https://github.com/timlaing/app-unifi/actions
[issue]: https://github.com/timlaing/app-unifi/issues
[issues-shield]: https://img.shields.io/github/issues/timlaing/app-unifi.svg
[license-shield]: https://img.shields.io/github/license/timlaing/app-unifi.svg
[maintainer]: https://github.com/timlaing
[maintenance-shield]: https://img.shields.io/maintenance/yes/2026.svg
[project-stage-shield]: https://img.shields.io/badge/project%20stage-production%20ready-brightgreen.svg
[releases-shield]: https://img.shields.io/github/release/timlaing/app-unifi.svg
[releases]: https://github.com/timlaing/app-unifi/releases
[sonar]: https://sonarcloud.io/summary/new_code?id=timlaing_app-unifi
[sonar-bugs-shield]: https://sonarcloud.io/api/project_badges/measure?project=timlaing_app-unifi&metric=bugs
[sonar-debt-shield]: https://sonarcloud.io/api/project_badges/measure?project=timlaing_app-unifi&metric=sqale_index
[sonar-duplication-shield]: https://sonarcloud.io/api/project_badges/measure?project=timlaing_app-unifi&metric=duplicated_lines_density
[sonar-maintainability-shield]: https://sonarcloud.io/api/project_badges/measure?project=timlaing_app-unifi&metric=sqale_rating
[sonar-ncloc-shield]: https://sonarcloud.io/api/project_badges/measure?project=timlaing_app-unifi&metric=ncloc
[sonar-reliability-shield]: https://sonarcloud.io/api/project_badges/measure?project=timlaing_app-unifi&metric=reliability_rating
[sonar-security-shield]: https://sonarcloud.io/api/project_badges/measure?project=timlaing_app-unifi&metric=security_rating
[sonar-shield]: https://sonarcloud.io/api/project_badges/measure?project=timlaing_app-unifi&metric=alert_status
[sonar-smells-shield]: https://sonarcloud.io/api/project_badges/measure?project=timlaing_app-unifi&metric=code_smells
[sonar-vulnerabilities-shield]: https://sonarcloud.io/api/project_badges/measure?project=timlaing_app-unifi&metric=vulnerabilities
[stargazers]: https://github.com/timlaing/app-unifi/stargazers
[stars-shield]: https://img.shields.io/github/stars/timlaing/app-unifi.svg
[upstream]: https://github.com/hassio-addons/app-unifi
