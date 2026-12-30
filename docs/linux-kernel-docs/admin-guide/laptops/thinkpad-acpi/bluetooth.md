---
title: "ThinkPad ACPI Extras Driver: Bluetooth"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/laptops/thinkpad-acpi.html#bluetooth"
license: "GPL-2.0-only"
part_of: "admin-guide/laptops/thinkpad-acpi.md"
---

# ThinkPad ACPI Extras Driver: Bluetooth

procfs: /proc/acpi/ibm/bluetooth

sysfs device attribute: bluetooth_enable (deprecated)

sysfs rfkill class: switch "tpacpi_bluetooth_sw"

This feature shows the presence and current state of a ThinkPad Bluetooth device in the internal ThinkPad CDC slot.

If the ThinkPad supports it, the Bluetooth state is stored in NVRAM, so it is kept across reboots and power-off.

## Procfs notes

If Bluetooth is installed, the following commands can be used:

```
echo enable > /proc/acpi/ibm/bluetooth
echo disable > /proc/acpi/ibm/bluetooth
```

## Sysfs notes

> If the Bluetooth CDC card is installed, it can be enabled / disabled through the "bluetooth_enable" thinkpad-acpi device attribute, and its current status can also be queried.
>
> enable:
>
> > - 0: disables Bluetooth / Bluetooth is disabled
> > - 1: enables Bluetooth / Bluetooth is enabled.
>
> Note: this interface has been superseded by the generic rfkill class. It has been deprecated, and it will be removed in year 2010.
>
> rfkill controller switch "tpacpi_bluetooth_sw": refer to [Documentation/driver-api/rfkill.rst](https://www.kernel.org/doc/html/v6.18/driver-api/rfkill.html) for details.
