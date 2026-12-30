---
title: "Gammastep"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Gammastep"
license: "GFDL-1.3-or-later"
categories: ["Wayland", "Eye candy"]
revision: 882883
updated: "2026-08-06"
---

# Gammastep

**Related articles**

- [Backlight](Backlight.md)
- [Redshift](Redshift.md)

[gammastep](https://gitlab.com/chinstrap/gammastep) is a fork of [Redshift](Redshift.md) for [Wayland](Wayland.md). It adjusts the color temperature of your screen according to your surroundings.

## Installation

[Install](Help/Reading.md#installation-of-packages) [gammastep](https://archlinux.org/packages/?name=gammastep).

## Configuration

A configuration file is not required but is useful for saving custom configurations and manually defining the location in case of issues with the automatic location provider. An example configuration can be found in [gammastep.conf.sample](https://gitlab.com/chinstrap/gammastep/-/blob/master/gammastep.conf.sample).

The configuration file should be saved in `$XDG_CONFIG_HOME/gammastep/config.ini`. If `XDG_CONFIG_HOME` is unset, the default of `~/.config` is used.

## Usage

### Manual way

Run the command:

```
$ gammastep
```

### systemd way

[Enable](Help/Reading.md#control-of-systemd-units)/[start](Help/Reading.md#control-of-systemd-units) `gammastep.service` [user unit](Systemd/User.md).
