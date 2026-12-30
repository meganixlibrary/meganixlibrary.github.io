---
title: "Rockbox"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Rockbox"
license: "GFDL-1.3-or-later"
categories: ["Mobile devices"]
revision: 886219
updated: "2026-09-25"
---

# Rockbox

**Related articles**

- [Codecs](Codecs_and_containers.md)
- [FAT](FAT.md)

[Rockbox](https://www.rockbox.org) is a free replacement firmware for digital audio players (MP3 players). Its enhancements include support for pretty much all [codecs](Codecs_and_containers.md), advanced sound settings, applications, utilities and games.

> **Tip:** Rockbox can often be installed alongside the original firmware.

[Check](https://www.rockbox.org/) if your device has a usable Rockbox port.

## Installation

### Rockbox Utility

The official tool to manage Rockbox can be [installed](Help/Reading.md#installation-of-packages) with the [rbutil](https://archlinux.org/packages/?name=rbutil) package. [Rockbox Utility](https://www.rockbox.org/wiki/RockboxUtility) can install the replacement boot loader, the main firmware, and any extra features like fonts, themes and applications.

### Installing Rockbox on your device

The Rockbox project has fantastic [install instructions](https://www.rockbox.org/manual.shtml). Follow them for details.

#### Boot loader

It is recommended to install the boot loader using [#Rockbox Utility](Rockbox.md#rockbox-utility). For Rockbox Utility to detect your player, it must have write access to the internal disk of the player.

> **Tip:** As you need write access to the player disk, you could grant that when [mounting](File_systems.md#mount-a-file-system). For example:
> ```
> # mount -o uid=1000,gid=1000 /dev/sdb /mnt
> ```

## Backup

[#Rockbox Utility](Rockbox.md#rockbox-utility) can make backups of your device.
