---
title: "init"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Init"
license: "GFDL-1.3-or-later"
categories: ["Init"]
revision: 875248
updated: "2026-05-15"
---

# init

**Related articles**

- [Arch boot process](Arch_boot_process.md)
- [ConsoleKit](ConsoleKit.md)
- [Init package guidelines](https://wiki.archlinux.org/title/Init_package_guidelines)

> **Warning:** Arch Linux only has official support for [systemd](Systemd.md). [\[1\]](https://lists.archlinux.org/archives/list/arch-general@lists.archlinux.org/message/RSVHZP56KEQ4C6PRTROIMJRM45MTOFK7/) When using a different init system, please mention so in support requests.

[Init](https://en.wikipedia.org/wiki/Init) is the first process started during system boot. It is a daemon process that continues running until the system is shut down. Init is the direct or indirect ancestor of all other processes, and automatically adopts all orphaned processes. It is started by the kernel using a hard-coded filename; if the kernel is unable to start it, [panic](Kernel.md#kernel-panics) will result. Init is typically assigned [process identifier](https://en.wikipedia.org/wiki/process_identifier) 1.

The init *scripts* (or *rc*) are launched by the init process to guarantee basic functionality on system start and shutdown. This includes (un)mounting of [file systems](File_systems.md) and launching of [daemons](Systemd.md). A *service manager* takes this one step further by providing active control over launched processes, or [process supervision](https://en.wikipedia.org/wiki/Process_Supervision). An example is to monitor for crashes and restart processes accordingly.

These components combine to the init *system*. Some inits include the service manager in the init process, or have init scripts in close relation to them. These inits are below referred to as *integrated*, though entries in different categories may explicitly depend on each other.

## Inits (integrated)

- **anopa** — Init system built around the s6 supervision suite.
  <https://jjacky.com/anopa/> || [anopa](https://aur.archlinux.org/packages/anopa/) (AUR)

- **GNU Shepherd** — Init system written in [Guile](https://www.gnu.org/software/guile/).
  <https://www.gnu.org/software/shepherd/> || [shepherd](https://aur.archlinux.org/packages/shepherd/) (AUR)

- **[OpenRC](OpenRC.md)** — Dependency-based init system.
  <https://www.gentoo.org/proj/en/base/openrc/> || [openrc](https://aur.archlinux.org/packages/openrc/) (AUR) [openrc-arch-services-git](https://aur.archlinux.org/packages/openrc-arch-services-git/) (AUR)

- **[systemd](Systemd.md)** — Dependency-based init system with aggressive parallelization, process supervision using cgroups, and the ability to depend on a given mount point or dbus service.
  <https://systemd.io/> || [systemd](https://archlinux.org/packages/?name=systemd)

## Inits

- **[BusyBox](BusyBox.md)** — Utilities for rescue and embedded systems.
  <https://busybox.net/> || [busybox](https://archlinux.org/packages/?name=busybox)

- **sinit** — Simple init initially based on Rich Felker’s minimal init.
  <https://core.suckless.org/sinit> || [sinit](https://aur.archlinux.org/packages/sinit/) (AUR)

## Init scripts

- **kisslinux-init** — Init framework of KISS Linux.
  <https://github.com/kisslinux/init> || [kisslinux-init](https://aur.archlinux.org/packages/kisslinux-init/) (AUR)

## Service managers

- **[Monit](Monit.md)** — Monit is a process supervision tool for Unix and Linux. With monit, system status can be viewed directly from the command line, or via the native HTTP(S) web server.
  <https://mmonit.com/monit/> || [monit](https://archlinux.org/packages/?name=monit)

- **perp** — Persistent process (service) supervisor and management framework for UNIX.
  <http://b0llix.net/perp/> || [perp](https://aur.archlinux.org/packages/perp/) (AUR)

- **[runit](Runit.md)** — UNIX init scheme with service supervision, a replacement for SysVinit, and other init schemes.
  <https://smarden.org/runit/> || [busybox](https://archlinux.org/packages/?name=busybox)

- **s6** — Small suite of programs for UNIX, designed to allow service supervision in the line of daemontools and runit.
  <https://skarnet.org/software/s6/> || [s6](https://aur.archlinux.org/packages/s6/) (AUR)

- **Supervisor** — A system that allows its users to monitor and control processes on UNIX-like operating systems.
  <https://supervisord.org/> || [supervisor](https://archlinux.org/packages/?name=supervisor)

## Configuration

### Migrate running services

To run daemons under the new init, save a list of running daemons:

```
$ systemctl list-units --state=running "*.service" > daemons.list
```

and configure the [#Init scripts](Init.md#init-scripts) accordingly. See also [\[2\]](https://unix.stackexchange.com/questions/175380/how-to-list-all-running-daemons).

> **Note:** [systemd-tmpfiles(8)](https://man.archlinux.org/man/systemd-tmpfiles.8), [kernel modules](Kernel_module.md) and [sysctl](Sysctl.md) may also need configuration.

### logind

[logind](https://www.freedesktop.org/wiki/Software/systemd/logind/) requires *systemd* to be the init process. [\[3\]](https://systemd.io/PORTABILITY_AND_STABILITY/) As such, [local sessions](General_troubleshooting.md#session-permissions) and other functionality is not available.

### Device permissions

Add users to respective [user groups](Users_and_groups.md#group-management) for device access and reboot. Current group membership should first be checked with `id user`.

```
# usermod -a -G video,audio,power,disk,storage,optical,lp,scanner,input user
```

See also [Users and groups#Pre-systemd groups](Users_and_groups.md#pre-systemd-groups). To create group rules for use with [Polkit](Polkit.md), see [Polkit#Bypass password prompt](Polkit.md#bypass-password-prompt).

### Rootless X

> **The factual accuracy of this article or section is disputed.** **Reason:** People on [Void Linux](https://github.com/void-linux/void-docs/issues/547) can get X runnning rootless even without logind, we should probably promote this instead of suggesting to run X as root. (Discuss in [Talk:Init#rootless X void workaround](https://wiki.archlinux.org/title/Talk:Init#rootless_X_void_workaround))

As `Xorg.wrap` does not check if logind is active [\[4\]](https://bugs.freedesktop.org/show_bug.cgi?id=86975#c5), root rights for Xorg need be [enabled manually](Xorg.md#xorg-as-root).

### Power management

See [pm-utils](https://aur.archlinux.org/packages/pm-utils/) (AUR) and [acpid](Acpid.md) to replace [Power management with systemd](Systemd.md#power-management).

### Scheduled tasks

Arch uses [timer](Systemd/Timers.md) files instead of [cron](Cron.md) by default.

### Dbus

> **This article or section needs expansion.** **Reason:** Explanative section removed with [458617](https://wiki.archlinux.org/title/Special:Diff/458617) (Discuss in [Talk:Init](https://wiki.archlinux.org/title/Talk:Init))

User instances of *dbus-daemon* are launched by [systemd/User](Systemd/User.md) [\[5\]](https://archlinux.org/news/d-bus-now-launches-user-buses/). When requiring IPC between desktop applications, restore `30-dbus.sh`:

`/etc/X11/xinit/xinitrc.d/30-dbus.sh`
```
#!/bin/bash

# launches a session dbus instance
if [ -z "${DBUS_SESSION_BUS_ADDRESS-}" ] && type dbus-launch >/dev/null; then
  eval $(dbus-launch --sh-syntax --exit-with-session)
fi
```

## Tips and tricks

### systemd-nspawn

[systemd-nspawn](Systemd-nspawn.md) is a tool for systemd systems. Since Linux 2.6.19, it is possible, however, to run systemd on a non-systemd system by using PID namespace. For it, the kernel needs to be configured with `CONFIG_PID_NS` and `CONFIG_NAMESPACES`).

The PID namespace creates a new hierarchy of processes starting with PID 1. In addition to this, systemd requires a chrooted root filesystem to be mounted. Hence, you have to at least make a bind mount, because otherwise some services will fail with

```
"Failed at step NAMESPACE spawning" due to "Invalid operation" 
```

as systemd tries to remount the root with `private` option.

To setup a chroot with a new PID namespace, you can use jchroot.[\[6\]](https://vincent.bernat.im/en/blog/2011-jchroot-isolation.html) [\[7\]](https://github.com/vincentbernat/jchroot). Make sure not to mount `/proc` inside the new root before chrooting, otherwise systemd will detect the chroot environment. You can mount it later once systemd is running.

### Replacing udev

> **Warning:** Replacing udev is not required as *systemd-udev* is functional without *systemd* as PID 1. Some replacements can also not coexist with [systemd](https://archlinux.org/packages/?name=systemd)—ensure an alternative init is booted **prior** to their installation.

- **mdev** — Device manager for usage in embedded systems.
  <https://git.busybox.net/busybox/plain/docs/mdev.txt> || [busybox](https://archlinux.org/packages/?name=busybox)

- **smdev** — smdev is a simple program to manage device nodes. It is mostly compatible with mdev but does not have all of its features.
  <https://git.suckless.org/smdev/> || [smdev](https://aur.archlinux.org/packages/smdev/) (AUR)

## See also

- [Debian:Debate/initsystem](https://wiki.debian.org/Debate/initsystem)
- [How to run s6-svscan as process 1](https://skarnet.org/software/s6/s6-svscan-1.html)
- [Replace systemd with busybox + minirc](https://bbs.archlinux.org/viewtopic.php?id=162606&p=1)
- [Init vs. runsv](https://busybox.net/~vda/init_vs_runsv.html)
- [Demystifying the init system](https://felipec.wordpress.com/2013/11/04/init/)
- [A history of modern init systems (1992-2015)](https://web.archive.org/web/20201108092524/https://blog.darknedgy.net/technology/2015/09/05/0/)
- [Gentoo:Comparison of init systems](https://wiki.gentoo.org/wiki/Comparison_of_init_systems)
- [InitWare: Contributors' Study Guide](https://github.com/InitWare/InitWare/wiki/Contributors'-Study-Guide)
- [The nosh package](https://jdebp.uk/Softwares/nosh/)
