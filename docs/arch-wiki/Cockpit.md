---
title: "Cockpit"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Cockpit"
license: "GFDL-1.3-or-later"
categories: ["System administration", "Web admin interfaces"]
revision: 886545
updated: "2026-10-01"
---

# Cockpit

[Cockpit](https://cockpit-project.org/) is a browser-based administration tool for Linux, sponsored by Red Hat.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [cockpit](https://archlinux.org/packages/?name=cockpit) package. Check the optional dependencies to see what packages are required to manage network connections, packages and hard disks.

For additional features, install one of the following packages:

- [cockpit-machines](https://archlinux.org/packages/?name=cockpit-machines) for managing virtual machines using [libvirt](Libvirt.md)
- [cockpit-podman](https://archlinux.org/packages/?name=cockpit-podman) for managing [Podman](Podman.md) containers (replaces the deprecated cockpit-docker)
- [cockpit-storaged](https://archlinux.org/packages/?name=cockpit-storaged) for configuring and monitoring storage, disks and mounts on the system.
- [cockpit-pacman](https://archlinux.org/packages/?name=cockpit-pacman) for managing system packages.
- [cockpit-files](https://archlinux.org/packages/?name=cockpit-files) for accessing files.
- [networkmanager](https://archlinux.org/packages/?name=networkmanager) for managing Networking.
- [firewalld](https://archlinux.org/packages/?name=firewalld) for managing the Firewall using the Cockpit in Networking.
- [udisks2](https://archlinux.org/packages/?name=udisks2) for managing Storage.
- [pcp](https://archlinux.org/packages/?name=pcp) for reading PCP metrics and loading PCP archives.

## Usage

[Start/enable](Help/Reading.md#control-of-systemd-units) the `cockpit.socket` unit to start Cockpit [\[1\]](https://cockpit-project.org/running.html#archlinux).

Visit <https://localhost:9090/> in a web browser to use Cockpit. Log in with your Linux account and password.

## Configuration

### TLS certificate

By default, Cockpit uses a self-signed TLS certificate. To use a proper certificate, put a certificate with suffix `.cert` and a corresponding key with suffix `.key` in the `/etc/cockpit/ws-certs.d/` directory. Cockpit will use the last `*.cert` file in that folder, in alphabetical order, falling back on `0-self-signed.cert`. The cert and key have to be readable by the *cockpit-ws* user. Restart `cockpit.service` to apply. See [the page in the official docs](https://cockpit-project.org/guide/latest/https.html) for more information.

### Limit network access to the interface to local address only

By default, Cockpit listen on all network interfaces (`0.0.0.0`) on port 9090, for security reasons, one may want to limit the exposition of the interface to a specific one only or change the default port.

For example, for the interface to listen only on the local address, create a [drop-in file](Systemd.md#drop-in-files):

`/etc/systemd/system/cockpit.socket.d/listen.conf`
```
[Socket]
ListenStream=
ListenStream=127.0.0.1:9090
FreeBind=yes
```

Alternatively, you can use a unix domain socket instead of IP:Port binding, by setting the ListenStream to a path of your choice like `/var/run/cockpit.sock`, to be then used in a [web server](List_of_applications/Internet/web-servers.md) with reverse proxy capabilities.

Be aware, the Cockpit login MOTD should be disabled in this case, as the presented text will no longer be relevant to you.

See [the page in the official docs](https://cockpit-project.org/guide/latest/listen) for more information.

### Hide login MOTD

By default, Cockpit shows a MOTD on either TTY login or SSH. [pam_motd(8)](https://man.archlinux.org/man/pam_motd.8) recommends creating a symbolic link to hide these messages, but simply removing the files will also work:

```
# rm /etc/motd.d/cockpit /etc/issue.d/cockpit.issue
```

To avoid pacman re-creating the original files when [cockpit](https://archlinux.org/packages/?name=cockpit) is upgraded, create a [NoExtract](https://wiki.archlinux.org/title/Pacman#Skip_files_from_being_installed_to_system) rule.

To avoid cockpit re-creating cockpit.issue on reboot, override ExecStart of cockpit-issue.service with /usr/bin/true.
