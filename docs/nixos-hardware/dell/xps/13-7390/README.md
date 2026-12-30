---
title: "Dell XPS 13 7390"
source: "nixos-hardware"
url: "https://github.com/NixOS/nixos-hardware/blob/d53962be76d4a0852b24401eb6c65904cfb3b7fb/dell/xps/13-7390/README.wiki"
license: "CC0-1.0"
---

# Dell XPS 13 7390

## Installation

You need to disable RAID and use AHCI instead as described [here](https://wiki.ubuntu.com/Dell/XPS/XPS-13-7390-2-in-1).

## Known Issues

If your BIOS version is greater than or equal to 1.0.13, you may need to add

`systemd.sleep.extraConfig = "SuspendState=freeze";`

to your `configuration.nix` if you cannot wake from "Sleep". See reference [here](https://askubuntu.com/a/1194128).

## Firmware upgrades

Note that this device is supported by [fwupd](https://fwupd.org/). To perform updates, simply use `fwupdmgr`.
