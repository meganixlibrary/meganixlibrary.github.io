---
title: "COSMIC"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/COSMIC"
license: "GFDL-1.3-or-later"
aliases: ["Libcosmic"]
categories: ["Desktop environments"]
revision: 878429
updated: "2026-06-08"
---

# COSMIC

**Related articles**

- [Desktop environment](Desktop_environment.md)
- [greetd](Greetd.md)

[COSMIC](https://en.wikipedia.org/wiki/COSMIC_%28desktop_environment%29) is the [desktop environment](Desktop_environment.md) made for Pop!\_OS. It was originally a heavily modified version of [GNOME](GNOME.md) but was later [remade](https://system76.com/blog/post/more-on-cosmic-de-to-kick-off-2023) from scratch in the [Rust](Rust.md) programming language, using the [iced](https://iced.rs) cross platform GUI library for Rust, and [Smithay](https://github.com/Smithay/smithay) as building blocks for its compositor, cosmic-comp. Cosmic-comp is comparable to smithay's own anvil compositor demonstration, just like the [Wayland](Wayland.md) project uses Weston as a demo compositor. Its first release is called **Epoch**.

## Installation

COSMIC can be [installed](Help/Reading.md#installation-of-packages) via [cosmic-session](https://archlinux.org/packages/?name=cosmic-session) or the [cosmic](https://archlinux.org/groups/x86_64/cosmic/) group.

> **Tip:** When building [cosmic-session-git](https://aur.archlinux.org/packages/cosmic-session-git/) (AUR), beware the [cosmic-applets-git](https://aur.archlinux.org/packages/cosmic-applets-git/) (AUR) dependency needs more than 8GB of RAM. Restricting linking to one job is an option to get it built. If you build it repeatedly, setting the `CARGO_TARGET_DIR` [environment variable](Environment_variables.md) helps downloading less often:
> ```
> MOLD_JOBS=1 CARGO_TARGET_DIR=/tmp/mytarget
> ```

### Individual components coming as dependencies of cosmic-session

COSMIC comprises a compositor, library, and applets, which may be installed as parts. [cosmic-comp](https://archlinux.org/packages/?name=cosmic-comp), [cosmic-applets](https://archlinux.org/packages/?name=cosmic-applets), [cosmic-app-library](https://archlinux.org/packages/?name=cosmic-app-library), [cosmic-bg](https://archlinux.org/packages/?name=cosmic-bg), [cosmic-icon-theme](https://archlinux.org/packages/?name=cosmic-icon-theme), [cosmic-launcher](https://archlinux.org/packages/?name=cosmic-launcher), [cosmic-notifications](https://archlinux.org/packages/?name=cosmic-notifications), on screen display to overlay messages with [cosmic-osd](https://archlinux.org/packages/?name=cosmic-osd), a dock and panel with [cosmic-panel](https://archlinux.org/packages/?name=cosmic-panel), [cosmic-settings](https://archlinux.org/packages/?name=cosmic-settings), and others.

### Independent components

An editor, [cosmic-text-editor](https://archlinux.org/packages/?name=cosmic-text-editor), a file manager [cosmic-files](https://archlinux.org/packages/?name=cosmic-files), a terminal, [cosmic-terminal](https://archlinux.org/packages/?name=cosmic-terminal), a multimedia player [cosmic-player](https://archlinux.org/packages/?name=cosmic-player), and wallpapers, [cosmic-wallpapers](https://archlinux.org/packages/?name=cosmic-wallpapers) are provided.

### Network shares in COSMIC Files

To connect to network shares in COSMIC Files, the relevant [GVFS](File_manager_functionality.md#mounting) package needs to be installed:

| Protocol | Package |
|---|---|
| AppleTalk | [gvfs](https://archlinux.org/packages/?name=gvfs) |
| File Transfer Protocol (FTP) | [gvfs](https://archlinux.org/packages/?name=gvfs) |
| Network File System (NFS) | [gvfs-nfs](https://archlinux.org/packages/?name=gvfs-nfs) |
| Server Message Block (SMB) | [gvfs-smb](https://archlinux.org/packages/?name=gvfs-smb) |
| SSH | [gvfs](https://archlinux.org/packages/?name=gvfs) |
| WebDAV | [gvfs-dnssd](https://archlinux.org/packages/?name=gvfs-dnssd) |

COSMIC doesn't provide a secrets store/keyring, so to remember passwords, install a secrets storage component such as [gnome-keyring](https://archlinux.org/packages/?name=gnome-keyring). See also [GNOME/Keyring](GNOME/Keyring.md).

## Starting

The easiest way to start COSMIC is through a [display manager](Display_manager.md), where it will show up as an additional option after installation, alongside [GNOME](GNOME.md), [KDE Plasma](KDE/installation.md#plasma), etc.

To start COSMIC directly from the console, run:

```
$ start-cosmic
```

### Using Cosmic Greeter

COSMIC ships [cosmic-greeter](https://archlinux.org/packages/?name=cosmic-greeter), a [display manager](Display_manager.md) based on [greetd](Greetd.md). To use it, [enable](Help/Reading.md#control-of-systemd-units) `cosmic-greeter.service`.

## Configuration

The [panel](https://github.com/pop-os/cosmic-panel) can be used to configure besides using the settings applet, [examples of applets](https://github.com/pop-os/cosmic-applets) are provided.

### SSH_AUTH_SOCK not set

The `$SSH_AUTH_SOCK not set` message appears briefly at login with Cosmic Login Manager when the variable has not been properly configured for use with SSH.

To use the GNOME Keyring as a wrapper around ssh-agent that automatically sets this variable, see [GNOME/Keyring#Setup gcr](GNOME/Keyring.md#setup-gcr)

To use the systemd service and manually set the environment variable, see [SSH keys#Start ssh-agent with systemd user](SSH_keys.md#start-ssh-agent-with-systemd-user).

### Night light

Because COSMIC DE does not yet implement the `wlr-gamma-control-unstable-v1` Wayland protocol (see [pop-os/cosmic-comp#2059](https://github.com/pop-os/cosmic-comp/issues/2059)), tools like wlsunset and gammastep cannot control [backlight](Backlight.md) color temperature from within a COSMIC session.

To work around this issue, you can directly adjust DRM gamma tables via libdrm from a TTY before the COSMIC DE compositor launches, using tools like [redshift](https://archlinux.org/packages/?name=redshift) or [Gammastep](Gammastep.md). Another option is to use [drm-colortemp](https://github.com/jjo/drm-colortemp) or [nebula-drm-git](https://aur.archlinux.org/packages/nebula-drm-git/) (AUR) which rely on a systemd service to automate the process.

## See also

- [COSMIC Welcome Page](https://system76.com/cosmic/)
- [System76 Blog](https://blog.system76.com/)
- [Pop!\_OS Welcome Page](https://pop.system76.com/)
- [COSMIC shifting from GNOME to rust-based DE](https://www.omgubuntu.co.uk/2021/11/system76-is-building-its-own-desktop-environment)
