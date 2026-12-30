---
title: "Ly"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Ly"
license: "GFDL-1.3-or-later"
categories: ["Display managers"]
revision: 883061
updated: "2026-08-10"
---

# Ly

**Related articles**

- [Display manager](Display_manager.md)

[Ly](https://codeberg.org/fairyglade/ly) is a lightweight TUI (ncurses-like) [display manager](Display_manager.md) for Linux and BSD, designed with portability in mind (e.g. it does not require systemd to run).

## Installation

[Install](Help/Reading.md#installation-of-packages) the [ly](https://archlinux.org/packages/?name=ly) package. For xserver support install [xorg-xauth](https://archlinux.org/packages/?name=xorg-xauth)

### Dependencies

For the full *Ly* experience, Optionally install [brightnessctl](https://archlinux.org/packages/?name=brightnessctl) and [durdraw](https://aur.archlinux.org/packages/durdraw/) (AUR) for screen brightness changer and custom animations.

## Usage

Two steps are required to start *Ly* at boot. First make sure to [enable](Help/Reading.md#control-of-systemd-units) `ly@ttyX.service`, then [disable](Help/Reading.md#control-of-systemd-units) `getty@ttyX.service` where *X* stands for a number from 1 to 6.

If you use systemd-logind to dynamically start `autovt@.service` instances when the switch to a new TTY occurs, any *ly* instances for TTYs except the default TTY need to be enabled using a different mechanism, see [Ly documentation](https://codeberg.org/fairyglade/ly#systemd) for instructions and [systemd#Using units](Systemd.md#using-units) for information on template units.

## Configuration

System-wide ly configuration files are in `/etc/ly/config.ini` while user configuration files are in `~/.config/ly`

## Troubleshooting

### Login box has garbled characters

Make sure you have consolefont loaded before kms in your mkinitcpio.conf.

`/etc/mkinitcpio.conf`
```
 HOOKS=(base udev autodetect microcode modconf consolefont kms keyboard keymap block filesystems fsck)
```

## See also

- [official Ly repository](https://codeberg.org/fairyglade/ly)
- [Ly on Github (mirror)](https://github.com/fairyglade/ly)
- [emptty Display Manager](https://github.com/tvrzna/emptty/)
- [Lemurs Display Manager](https://github.com/coastalwhite/lemurs)
