---
title: "Slock"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Slock"
license: "GFDL-1.3-or-later"
categories: ["X server", "Suckless"]
revision: 885876
updated: "2026-09-18"
---

# Slock

**Related articles**

- [Session lock](Session_lock.md)
- [List of applications/Security#Screen lockers](List_of_applications/Security.md#screen-lockers)

Slock, or the "Simple X display locker", is a display locker for [X](Xorg.md) that aims to be minimal, fast, and lightweight.[\[1\]](https://tools.suckless.org/slock/).

## Installation

[Install](Help/Reading.md#installation-of-packages) the [slock](https://archlinux.org/packages/?name=slock) package.

## Configuration

Configuration is done by [editing](Systemd.md#editing-provided-units) the `config.h` header file and then recompiling the package. After configuration you should [create a package](https://wiki.archlinux.org/title/Creating_packages).

## Usage

Simply run `slock` to lock the screen. You can also provide an argument to be run after the screen has been locked:

```
$ slock cmd [arg ...]
```

To unlock the screen, just type your password.

## Tips and tricks

### Lock on suspend

[Create](Help/Reading.md#append-add-create-edit) the following service which locks the screen.

`/etc/systemd/system/slock@.service`
```
[Unit]
Description=Lock X session using slock for user %i
Before=sleep.target

[Service]
User=%i
Environment=DISPLAY=:0
ExecStart=/usr/bin/slock

[Install]
WantedBy=sleep.target
```

[Enable](Help/Reading.md#control-of-systemd-units) the `slock@user.service` systemd unit for it to take effect for the username *user*.

### Block VT switching and prevent killing X

*slock* recommends blocking VT switching so that the screen lock cannot be bypassed. For the same reason, *slock* recommends preventing users from killing the X server. See [Xorg#Block TTY access](Xorg.md#block-tty-access) and [Xorg#Prevent a user from killing X](Xorg.md#prevent-a-user-from-killing-x).

## See also

- [Official homepage](https://tools.suckless.org/slock/)
