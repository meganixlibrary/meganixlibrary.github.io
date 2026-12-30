---
title: "Trinity"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Trinity"
license: "GFDL-1.3-or-later"
aliases: ["TDE"]
categories: ["Desktop environments"]
revision: 869958
updated: "2026-03-26"
---

# Trinity

**Related articles**

- [Desktop environment](Desktop_environment.md)

From the Trinity Desktop Environment (TDE) [project page](https://trinitydesktop.org/):

TDE is a complete software desktop environment designed for Unix-like operating systems, intended for computer users preferring a traditional desktop model, and is free/libre software. Born as a fork of [KDE](KDE.md) 3.5 back in 2010, TDE is now a fully independent project with its own personality and development team, available for various Linux distributions, BSD and DilOS.

TDE depends on End of Life libraries like Qt 3, which they maintain themselves.

The Trinity applications and applets should also work with other desktop environments.

## Installation

### Binary packages

Install either the *tde-tdebase* package from the [trinity](https://wiki.archlinux.org/title/Unofficial_user_repositories#trinity) repository for a base Trinity environment, or *tde-meta* for a more complete one.

If you have any errors during an [upgrade](System_maintenance.md#upgrading-the-system), add the `0x8685AD8B` key by following [pacman/Package signing#Adding unofficial keys](https://wiki.archlinux.org/title/Pacman/Package_signing#Adding_unofficial_keys).

### Build from source

[Trinity Packaging repository](https://mirror.git.trinitydesktop.org/gitea/TDE/tde-packaging) contains `PKGBUILD` files for most Trinity packages in the `arch` folder.

The sources are in a git repository. More info on cloning it is at their [GIT information](https://wiki.trinitydesktop.org/Project_GIT_Information#Using_GIT) page.

The suggested build order is specified in the [How to Build TDE](https://wiki.trinitydesktop.org/How_to_Build_TDE) page.

See also [DeveloperWiki:Building in a clean chroot](https://wiki.archlinux.org/title/DeveloperWiki:Building_in_a_clean_chroot).

## Starting

### Manually

To start Trinity from the Linux console:

```
$ startx /opt/trinity/bin/starttde
```

See [xinit](Xinit.md) for more.

### Graphically

*tde-tdebase* comes with TDE Display Manager. To start it at boot, [enable](Help/Reading.md#control-of-systemd-units) the `tdm.service`.

## Tips and tricks

### Trinity "Kicker" panel with other desktop environments

To use the Trinity "kicker" Desktop Panel and Applets with another desktop environment, create this script and make it [executable](Help/Reading.md#make-executable). For Plasma5, use *System Settings > Startup and Shutdown > Autostart > Add Script*.

```
#!/bin/bash
/opt/trinity/bin/tdeinit
/opt/trinity/bin/kicker
/opt/trinity/bin/tdebuildsycoca --noincremental
```

## Troubleshooting

### TDE Display Manager

If you encounter any issues, the `default.target` may have to be manually configured. See [Display manager#Loading the display manager](Display_manager.md#loading-the-display-manager) for resolution.

## See also

- [TDE Git repositories](https://git.trinitydesktop.org/cgit/)
- [TDE Bugzilla](http://bugs.trinitydesktop.org/)
- [Mailing Lists](https://trinitydesktop.org/mailinglist.php)
- [Developers Web](https://wiki.trinitydesktop.org/Category:Developers)
- [QT and TQT Tutorials and Documentation](https://wiki.trinitydesktop.org/Category:Developers#Tutorials_and_Documentation_for_QT_and_TQT)
- [How To Build](https://wiki.trinitydesktop.org/Category:Developers#Building_and_Distributing_Trinity)
