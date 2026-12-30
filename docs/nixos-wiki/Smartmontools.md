---
title: "smartmontools"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Smartmontools"
license: "MIT"
updated: "2026-09-21"
revision: 34698
categories: ["Hardware", "Applications"]
aliases: ["Smartctl", "Smartd"]
---

# smartmontools

**smartmontools** is a package which provides tools for monitoring drives which support the [S.M.A.R.T.](https://en.wikipedia.org/wiki/Self-Monitoring,_Analysis_and_Reporting_Technology) system for monitoring hard drive health.

It includes the **smartd** and **smartctl** programs. smartd can be enabled on NixOS systems with the [`services.smartd`](https://search.nixos.org/options?show=services.smartd) module.

## Locating devices

It is important to use persistent methods of identification for disks, as device nodes are arbitrary and subject to change. The following command will print a list of storage devices, as well as partitions contained on them. When configuring smartd, you should use entries that are **not** suffixed with "-partX", as they refer to whole disks.

```bash
ls /dev/disk/by-id/
```

## Example

`/etc/nixos/configuration.nix`
```nix
{
  services.smartd = {
    enable = true;
    devices = [
      {
        device = "/dev/disk/by-id/ata-WDC-XXXXXX-XXXXXX"; # FIXME: Change this to your actual disk
      }
    ];
  };
}
```

## Detecting devices automatically

Instead of listing every device explicitly, smartd can be configured to automatically look for and monitor all detected disks by enabling [`services.smartd.autodetect`](https://search.nixos.org/options?show=services.smartd.autodetect). This is equivalent to adding a `DEVICESCAN` entry to a `smartd.conf` file.

Options applied to devices found this way can be adjusted with [`services.smartd.defaults.autodetected`](https://search.nixos.org/options?show=services.smartd.defaults.autodetected). **Most of the time you do not need to change this** because the default option already checks every attribute on the disk.

`/etc/nixos/configuration.nix`
```nix
{
  services.smartd = {
    enable = true;
    autodetect = true;
  };
}
```
