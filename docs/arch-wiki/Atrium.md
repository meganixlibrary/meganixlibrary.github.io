---
title: "atrium"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Atrium"
license: "GFDL-1.3-or-later"
categories: ["Display managers"]
revision: 882403
updated: "2026-07-27"
---

# atrium

**Related articles**

- [Display manager](Display_manager.md)
- [Multiseat](Multiseat.md)
- [Wayland](Wayland.md)

[atrium](https://github.com/kavau/atrium) is a Wayland [display manager](Display_manager.md) with first-class [multiseat](https://en.wikipedia.org/wiki/Multiseat_configuration) support. In a multiseat setup, multiple users share a single machine, each with their own monitor, keyboard, and mouse and an independent login session. atrium handles each seat automatically: it discovers seats, presents a login screen, authenticates users via [PAM](PAM.md), and launches their Wayland compositor.

> **Note:** atrium supports Wayland sessions only. X11 sessions are not supported.

## Installation

[Install](Help/Reading.md#installation-of-packages) [atrium](https://aur.archlinux.org/packages/atrium/) (AUR).

## Configuration

> **Note:** The default configuration works for most single-seat and standard multiseat setups. This step can be skipped unless something does not work or you need to customise compositor selection.

atrium reads two configuration files at startup:

- `/etc/atrium.conf` — daemon settings (compositor command, session policy, timeouts)
- `/etc/atrium-greeter.conf` — greeter settings (font size, screen blanking timeout, passwordless users)

Both files are installed with commented-out defaults. Refer to the inline comments for available options.

atrium discovers available sessions from `/usr/share/wayland-sessions/`. Any installed Wayland compositor that provides a `.desktop` file there will appear on the login screen automatically.

## Starting

To start atrium, [enable](Help/Reading.md#control-of-systemd-units) `atrium.service` and restart.

> **Note:**
> - Before enabling the [systemd](Systemd.md) service, [disable](Help/Reading.md#control-of-systemd-units) any other display manager.
> - [Starting](Help/Reading.md#control-of-systemd-units) it immediately will terminate any active graphical session.

## Multiseat

atrium has built-in multiseat support. Each seat requires its own GPU; atrium discovers seats via logind and launches an independent greeter on each one. Devices must be assigned to seats with `loginctl attach`, but no additional configuration is needed.

See [Multiseat Setup Guide](https://github.com/kavau/atrium/blob/main/doc/multiseat-setup.md) for a step-by-step device assignment guide.

## Known limitations

- **No hot-unplug** — seats and displays added at runtime are detected automatically, but seat or GPU *removal* while atrium is running is not yet handled.
- **Single password prompt** — PAM stacks that emit more than one prompt (2FA, fingerprint, hardware tokens) are not supported yet.

## See also

- [Releases and release notes](https://github.com/kavau/atrium/releases)
- [r/linux_multiseat](https://www.reddit.com/r/linux_multiseat/) — general Linux multiseat discussion
