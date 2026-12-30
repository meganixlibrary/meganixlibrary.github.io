---
title: "Fwupd"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Fwupd"
license: "MIT"
updated: "2026-08-12"
revision: 34299
categories: ["Server", "Desktop"]
---

# Fwupd

[fwupd](https://fwupd.org) is a simple daemon allowing you to update some devices' firmware, including UEFI for several machines.

Supported devices are listed [here](https://fwupd.org/lvfs/devices/) and [more are to come](https://fwupd.org/lvfs/vendors/).

## Installation

To use and install fwup daemon and user space client, add following part to your config:

```nix
services.fwupd.enable = true;
```

## Usage

To display all devices detected by *fwupd*:

```console
$ fwupdmgr get-devices
```

> **Note:** Listed devices may not be updatable through *fwupd* (*e.g.* Intel integrated graphics). Alternative vendor solutions may be provided instead.

To download the latest metadata from the [Linux Vendor Firmware Service (LVFS)](https://fwupd.org/):

```console
$ fwupdmgr refresh
```

To list updates available for any devices on the system:

```console
$ fwupdmgr get-updates
```

To install updates:

```console
$ fwupdmgr update
```

> **Note:**
>
> - Updates that can be applied live will be done immediately.
> - Updates that run at bootup will be staged for the next reboot.
> - The root user may be required to perform certain device updates.

## Troubleshooting

### UEFI ESP is not detected even though it is mounted

`WARNING: UEFI ESP partition not detected or configured`

Make sure your ESP has the partition type of `EFI System`
