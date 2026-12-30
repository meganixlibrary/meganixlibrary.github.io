---
title: "systemd.service(5): Options: ExitType="
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.service.html#ExitType="
license: "LGPL-2.1-or-later"
summary: "Service unit configuration"
part_of: "systemd.service.5/options.md"
---

# systemd.service(5): Options: ExitType=

Specifies when the manager should consider the service to be finished. One of `main` or `cgroup`:

- If set to `main` (the default), the service manager will consider the unit stopped when the main process, which is determined according to the `Type=`, exits.
- If set to `cgroup`, the service will be considered running as long as at least one process in the cgroup has not exited. This option cannot be used with `Type=``oneshot`.

It is generally recommended to use `ExitType=``main` when a service has a known forking model and a main process can reliably be determined. `ExitType=` `cgroup` is meant for applications whose forking model is not known ahead of time and which might not have a specific main process. It is well suited for transient or automatically generated services, such as graphical applications inside of a desktop environment.

Added in version 250.
