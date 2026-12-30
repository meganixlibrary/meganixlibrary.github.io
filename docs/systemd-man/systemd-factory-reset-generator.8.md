---
title: "systemd-factory-reset-generator(8)"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd-factory-reset-generator.html"
license: "LGPL-2.1-or-later"
summary: "Pull factory-reset-now.target into the initial boot transaction when factory reset has been requested"
---

# systemd-factory-reset-generator(8)

systemd-factory-reset-generator — Pull `factory-reset-now.target` into the initial boot transaction when factory reset has been requested

`/usr/lib/systemd/system-generators/systemd-factory-reset-generator`

## Description

`systemd-factory-reset-generator` is a generator that pulls `factory-reset-now.target` into the initial boot transaction when the factory reset operation has been requested, either via the `systemd.factory_reset=` kernel command line option or via the `FactoryResetRequest` EFI variable.

`systemd-factory-reset-generator` implements [systemd.generator(7)](systemd.generator.7.md).

## See Also

[systemd(1)](systemd.1.md), [systemd-factory-reset(8)](systemd-factory-reset.8.md), [Factory Reset](https://systemd.io/FACTORY_RESET)
