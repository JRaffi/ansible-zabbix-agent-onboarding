# Changelog

Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).
Versions: [Semantic Versioning](https://semver.org/).

## [Unreleased]

## [1.0.0] - 2026-12-23

First release.

### Added

- `install_agent.yml` installs Zabbix Agent 2 on Ubuntu and Debian and creates
  or updates the host through the Zabbix JSON-RPC API, on plain `ansible-core`.
- TLS PSK: generated once, reused on every later run.
- Hosts can be assigned to a proxy group (Zabbix 7.0+).
- The agent is pinned to one version (7.4.16) and held with `dpkg hold`.
- `update_config.yml` rolls out configuration changes without API calls.
- `make demo` runs everything against a throwaway Zabbix 7.4 with an
  Ubuntu 26.04 and a Debian 13 target.

### Fixed

- A timeout or HTTP error while writing the host was reported as success. The
  run now retries and then fails with the error.
- `make lint` returned success when ansible-lint found something.

[Unreleased]: https://github.com/JRaffi/ansible-zabbix-agent-onboarding/compare/v1.0.0...HEAD
[1.0.0]: https://github.com/JRaffi/ansible-zabbix-agent-onboarding/releases/tag/v1.0.0
