---
title: "systemd-machined.service(8)"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd-machined.service.html"
license: "LGPL-2.1-or-later"
summary: "Virtual machine and container registration manager"
---

# systemd-machined.service(8)

systemd-machined.service, systemd-machined — Virtual machine and container registration manager

`systemd-machined.service`

`/usr/lib/systemd/systemd-machined`

## Description

`systemd-machined` is a system service that keeps track of locally running virtual machines and containers.

`systemd-machined` is useful for registering and keeping track of both OS containers (containers that share the host kernel but run a full init system of their own and behave in most regards like a full virtual operating system rather than just one virtualized app) and full virtual machines (virtualized hardware running normal operating systems and possibly different kernels).

`systemd-machined` should *not* be used for registering/keeping track of application sandbox containers. A *machine* in the context of `systemd-machined` is supposed to be an abstract term covering both OS containers and full virtual machines, but not application sandboxes.

Machines registered with machined are exposed in various ways in the system. For example:

- Tools like [ps(1)](https://man7.org/linux/man-pages/man1/ps.1.html) will show to which machine a specific process belongs in a column of its own, and so will [gnome-system-monitor](https://help.gnome.org/users/gnome-system-monitor/) or [systemd-cgls(1)](systemd-cgls.1.md).
- systemd's various tools ([systemctl(1)](systemctl.1.md), [journalctl(1)](journalctl.1.md), [loginctl(1)](loginctl.1.md), [hostnamectl(1)](hostnamectl.1.md), [timedatectl(1)](timedatectl.1.md), [localectl(1)](localectl.1.md), [machinectl(1)](machinectl.1.md), ...) support the `-M` switch to operate on local containers instead of the host system.
- `systemctl list-machines` will show the system state of all local containers, connecting to the container's init system for that.
- systemctl's `--recursive` switch has the effect of not only showing the locally running services, but recursively showing the services of all registered containers.
- The `machinectl` command provides access to a number of useful operations on registered containers, such as introspecting them, rebooting, shutting them down, and getting a login prompt on them.
- The [sd-bus(3)](sd-bus.3.md) library exposes the [sd_bus_open_system_machine(3)](sd_bus_default.3.md) call to connect to the system bus of any registered container.
- The [nss-mymachines(8)](nss-mymachines.8.md) module makes sure all registered containers can be resolved via normal glibc [gethostbyname(3)](https://man7.org/linux/man-pages/man3/gethostbyname.3.html) or [getaddrinfo(3)](https://man7.org/linux/man-pages/man3/getaddrinfo.3.html) calls.

See [systemd-nspawn(1)](systemd-nspawn.1.md) for some examples on how to run containers with OS tools.

If you are interested in writing a VM or container manager that makes use of machined, please have look at [Writing Virtual Machine or Container Managers](https://systemd.io/WRITING_VM_AND_CONTAINER_MANAGERS). Also see the [New Control Group Interfaces](https://systemd.io/CONTROL_GROUP_INTERFACE).

The daemon provides both a C library interface (which is shared with [systemd-logind.service(8)](systemd-logind.service.8.md)) as well as a D-Bus interface and a Varlink interface. The library interface may be used to introspect and watch the state of virtual machines/containers. The bus interface provides the same but in addition may also be used to register or terminate machines. The Varlink interface may be used to register machines with optional extensions, e.g. with an SSH key / address; it can be queried with `varlinkctl introspect /run/systemd/machine/io.systemd.Machine io.systemd.Machine`. For more information please consult [sd-login(3)](sd-login.3.md) and [org.freedesktop.machine1(5)](org.freedesktop.machine1.5.md) and [org.freedesktop.LogControl1(5)](org.freedesktop.LogControl1.5.md).

A small companion daemon [systemd-importd.service(8)](systemd-importd.service.8.md) is also available, which implements importing, exporting, and downloading of container and VM images.

For each container registered with `systemd-machined.service` that employs user namespacing, users/groups are synthesized for the used UIDs/GIDs. These are made available to the system using the [User/Group Record Lookup API via Varlink](https://systemd.io/USER_GROUP_API), and thus may be resolved with [userdbctl(1)](userdbctl.1.md) or the usual glibc NSS calls.

## See Also

[systemd(1)](systemd.1.md), [machinectl(1)](machinectl.1.md), [systemd-nspawn(1)](systemd-nspawn.1.md), [nss-mymachines(8)](nss-mymachines.8.md), [systemd.special(7)](systemd.special.7.md), [org.freedesktop.machine1(5)](org.freedesktop.machine1.5.md), [ssh(1)](https://man7.org/linux/man-pages/man1/ssh.1.html)
