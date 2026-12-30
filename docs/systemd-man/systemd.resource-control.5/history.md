---
title: "systemd.resource-control(5): History"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.resource-control.html#History"
license: "LGPL-2.1-or-later"
summary: "Resource control unit settings"
part_of: "systemd.resource-control.5.md"
---

# systemd.resource-control(5): History

## systemd 252

Options for controlling the Legacy Control Group Hierarchy ([Control Groups version 1](https://docs.kernel.org/admin-guide/cgroup-v1/index.html)) are now fully deprecated: `CPUShares=weight`, `StartupCPUShares=weight`, `MemoryLimit=bytes`, `BlockIOAccounting=`, `BlockIOWeight=weight`, `StartupBlockIOWeight=weight`, `BlockIODeviceWeight=device weight`, `BlockIOReadBandwidth=device bytes`, `BlockIOWriteBandwidth=device bytes`. Please switch to the unified cgroup hierarchy.

## systemd 258

`CPUAccounting=` setting is deprecated, because it is always available on the unified cgroup hierarchy and such setting has no effect.
