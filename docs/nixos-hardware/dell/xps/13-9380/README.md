---
title: "Dell XPS 13 9380"
source: "nixos-hardware"
url: "https://github.com/NixOS/nixos-hardware/blob/d53962be76d4a0852b24401eb6c65904cfb3b7fb/dell/xps/13-9380/README.wiki"
license: "CC0-1.0"
---

# Dell XPS 13 9380

## Firmware upgrades

Note that this device is supported by [fwupd](https://fwupd.org/). To perform firmware upgrades use `fwupdmgr` to perform updates.

## Battery drain when sleeping

The laptop uses the S2 sleep mode by default instead of S3, which leads to draining a lot of battery during sleep.

See <https://wiki.archlinux.org/index.php/Dell_XPS_13_(9370)#Power_Management> and <https://bugzilla.kernel.org/show_bug.cgi?id=199689#c3> for reference
