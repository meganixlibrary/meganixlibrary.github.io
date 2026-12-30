---
title: "systemd.service(5): Description"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.service.html#Description"
license: "LGPL-2.1-or-later"
summary: "Service unit configuration"
part_of: "systemd.service.5.md"
---

# systemd.service(5): Description

A unit configuration file whose name ends in `.service` encodes information about a process controlled and supervised by systemd.

This man page lists the configuration options specific to this unit type. See [systemd.unit(5)](../systemd.unit.5.md) for the common options of all unit configuration files. The common configuration items are configured in the generic [Unit] and [Install] sections. The service specific configuration options are configured in the [Service] section.

Additional options are listed in [systemd.exec(5)](../systemd.exec.5.md), which define the execution environment the commands are executed in, and in [systemd.kill(5)](../systemd.kill.5.md), which define the way the processes of the service are terminated, and in [systemd.resource-control(5)](../systemd.resource-control.5.md), which configure resource control settings for the processes of the service.

The [systemd-run(1)](../systemd-run.1.md) command allows creating `.service` and `.scope` units dynamically and transiently from the command line.
