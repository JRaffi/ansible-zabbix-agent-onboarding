# Contributing

- `make lint` runs ansible-lint and shellcheck. Both must be installed.
- `make demo` runs the playbook against a real Zabbix in containers. It needs
  Docker. CI runs both on every pull request, and both have to pass.
- Collections and `jmespath` stay out. The playbook has to run on a bare
  `ansible-core`, because every extra dependency has to be pinned on each
  controller.
- A changed setting needs its comment in `group_vars/all.yml` and its row in
  the README table.
- Add a line under `Unreleased` in `CHANGELOG.md`.
