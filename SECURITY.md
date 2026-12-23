# Security

Fixes go into the latest release only.

Report a vulnerability through
[a private security advisory](https://github.com/JRaffi/ansible-zabbix-agent-onboarding/security/advisories/new),
not in a public issue. Remove API tokens and PSKs from any output you attach.

The lab behind `make demo` uses default passwords and privileged containers
and publishes ports 8080 and 10051. That is intended: run it on a workstation,
not on a server that others can reach.
