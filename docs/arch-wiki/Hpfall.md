---
title: "hpfall"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Hpfall"
license: "GFDL-1.3-or-later"
categories: ["HP"]
revision: 886486
updated: "2026-09-30"
---

# hpfall

**Related articles**

- [Hard Drive Active Protection System](Hard_Drive_Active_Protection_System.md)

[hpfall](https://github.com/srijan/hpfall) is a simple daemon providing HDD shock protection for HP laptops supporting the feature officially called "HP Mobile Data Protection System 3D" or "HP 3D DriveGuard".

## Installation

[Install](Help/Reading.md#installation-of-packages) [hpfall-git](https://aur.archlinux.org/packages/hpfall-git/) (AUR).

## Configuration

You need to set your hard drive in the configuration file:

`/etc/conf.d/hpfall`
```
#
# Parameters to be passed to hpfall
#
DEVICE=/dev/sdX
```

[Start](Help/Reading.md#control-of-systemd-units) and [enable](Help/Reading.md#control-of-systemd-units) `hpfall.service`

## Usage

After rebooting with new kernel, check if `hp_accel` was initialized correctly through the [journal](Systemd/Journal.md#filtering-output).

> **Warning:** Be careful while performing this test and keep your laptop above something soft. Simulating free fall over the desk is a bad idea.

Find your HDD's unload_heads file:

```
# find /sys -name unload_heads
```

Go to its directory and run:

```
# watch --difference=permanent cat unload_heads
```

Lift your laptop into free space and simulate a free fall while holding it firmly with your hands (~10 cm should be enough). If the disk protection works, you should hear your HDD making "click" sound and see one of your laptop's LEDs flashing. The watch value's background should also permanently turn black.
