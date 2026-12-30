---
title: "OpenTabletDriver"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/OpenTabletDriver"
license: "MIT"
updated: "2026-11-06"
revision: 35340
categories: ["Hardware"]
---

# OpenTabletDriver

[OpenTabletDriver](https://opentabletdriver.net/) is an open source, cross-platform, low latency, user-mode tablet driver.

## Installing OpenTabletDriver

Install OpenTabletDriver, its daemon and GUI by:

`/etc/nixos/configuration.nix`
```nix
{ config, lib, pkgs, ... }:
{
  ...
  # Enable OpenTabletDriver
  hardware.opentabletdriver.enable = true;
  ...
}
```

## Troubleshooting

Check out the official [OpenTabletDriver Wiki](https://opentabletdriver.net/Wiki/FAQ/Linux)

> **Warning:** Do not run `otd-daemon` as root

But in case you do, run:

```bash
sudo rm /tmp/CoreFxPipe_OpenTabletDriver.Daemon
```

to stop the daemon from crashing when ran as user again.
