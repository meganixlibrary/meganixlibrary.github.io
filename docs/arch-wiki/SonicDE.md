---
title: "SonicDE"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/SonicDE"
license: "GFDL-1.3-or-later"
categories: ["Desktop environments"]
revision: 881415
updated: "2026-07-13"
---

# SonicDE

**Related articles**

- [Desktop environment](Desktop_environment.md)
- [KDE](KDE.md)
- [XLibre](XLibre.md)
- [Xorg](Xorg.md)
- [Display manager](Display_manager.md)
- [Window manager](Window_manager.md)
- [Qt](Qt.md)
- [SDDM](SDDM.md)

[SonicDE](https://sonicde.org/) (the Sonic Desktop Environment) is an X11-focused [desktop environment](Desktop_environment.md) based on forked [KDE](KDE.md) Plasma components. It aims to preserve and improve KDE's X11-specific code after upstream KDE announced that the Plasma X11 session will be removed in Plasma 6.8.

SonicDE currently consists of the customized KWin/X11 `sonic-win` [window manager](Window_manager.md) and [compositor](Compositor.md), Plasma Workspace-derived components, the Silver theme, an [SDDM](SDDM.md) theme, and support libraries.

## Installation

### SonicDE binary repository

The SonicDE project provides `x86_64` binary packages through an [unofficial user repository](https://wiki.archlinux.org/title/Unofficial_user_repositories).

[Install](Help/Reading.md#installation-of-packages) the *sonicde-meta* package from the [SonicDE](https://wiki.archlinux.org/title/Unofficial_user_repositories#SonicDE) repository.

The included packages replace installed KDE counterparts where needed. When prompted by pacman, confirm the replacements.

### AUR packages

Alternatively, [install](Help/Reading.md#installation-of-packages) SonicDE with the [sonicde-meta](https://aur.archlinux.org/packages/sonicde-meta/) (AUR) package.

### Migrating from KDE Plasma

If you are using KDE, [disable](Help/Reading.md#control-of-systemd-units) `plasmalogin.service` before installing SonicDE.

If the graphical session is interrupted during installation, switch to a [Linux console](Linux_console.md) (for example with `Ctrl+Alt+F3`) and complete the installation as described in [#Installation](SonicDE.md#installation). To use Sonic Login Manager, [enable/start](Help/Reading.md#control-of-systemd-units) `soniclogin.service`. Alternatively, continue using [SDDM](SDDM.md) or another X11-capable [display manager](Display_manager.md).

## Starting SonicDE

SonicDE is normally started through a [display manager](Display_manager.md).

### Using a display manager

To use Sonic Login Manager, [enable](Help/Reading.md#control-of-systemd-units) `soniclogin.service`. Other X11-capable display managers such as [SDDM](SDDM.md) can also be used.

After logging in, open *System Settings* and check the *About this System* page to verify that the running session is SonicDE.

## Configuration

SonicDE inherits many configuration concepts from KDE Plasma. Most desktop settings are configured through *System Settings*. For generic KDE/Plasma-derived configuration topics, see [KDE#Configuration](KDE/configuration.md).

For display-manager configuration, see [Display manager](Display_manager.md) and [SDDM](SDDM.md). For X11-specific configuration, see [Xorg](Xorg.md) and [XLibre](XLibre.md).

## Troubleshooting

### Graphical session interrupted during installation

If installation interrupts the graphical session, switch to a [Linux console](Linux_console.md) and complete the installation described in [#Installation](SonicDE.md#installation). To use Sonic Login Manager, [enable/start](Help/Reading.md#control-of-systemd-units) `soniclogin.service`.

### Login manager issues

If you cannot reach a graphical login screen, ensure that a display manager is [enabled](Help/Reading.md#control-of-systemd-units) and [started](Help/Reading.md#control-of-systemd-units). See [Display manager](Display_manager.md) and [SDDM](SDDM.md). If you use Sonic Login Manager, check the status of `soniclogin.service`.

For packaging issues, report problems to [sonicde-arch](https://github.com/sonicde-arch/sonicde-arch/issues) or to the relevant package repository in the [SonicDE Arch package repositories](https://github.com/orgs/sonicde-arch/repositories?q=topic%3Apackage).

### KDE configuration issues

Many configuration issues are shared with KDE Plasma because SonicDE is based on KDE/Plasma components. See [KDE#Troubleshooting](KDE/troubleshooting.md) for generic KDE troubleshooting.

## See also

- [SonicDE homepage](https://sonicde.org/)
- [SonicDE GitHub organization](https://github.com/Sonic-DE)
- [SonicDE for Arch Linux](https://sonicde-arch.github.io/)
