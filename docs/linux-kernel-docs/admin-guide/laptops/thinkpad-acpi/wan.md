---
title: "ThinkPad ACPI Extras Driver: WAN"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/laptops/thinkpad-acpi.html#wan"
license: "GPL-2.0-only"
part_of: "admin-guide/laptops/thinkpad-acpi.md"
---

# ThinkPad ACPI Extras Driver: WAN

procfs: /proc/acpi/ibm/wan

sysfs device attribute: wwan_enable (deprecated)

sysfs rfkill class: switch "tpacpi_wwan_sw"

This feature shows the presence and current state of the built-in Wireless WAN device.

If the ThinkPad supports it, the WWAN state is stored in NVRAM, so it is kept across reboots and power-off.

It was tested on a Lenovo ThinkPad X60. It should probably work on other ThinkPad models which come with this module installed.

## Procfs notes

If the W-WAN card is installed, the following commands can be used:

```
echo enable > /proc/acpi/ibm/wan
echo disable > /proc/acpi/ibm/wan
```

## Sysfs notes

> If the W-WAN card is installed, it can be enabled / disabled through the "wwan_enable" thinkpad-acpi device attribute, and its current status can also be queried.
>
> - **enable:**
>
>   - 0: disables WWAN card / WWAN card is disabled
>   - 1: enables WWAN card / WWAN card is enabled.
>
> Note: this interface has been superseded by the generic rfkill class. It has been deprecated, and it will be removed in year 2010.
>
> rfkill controller switch "tpacpi_wwan_sw": refer to [Documentation/driver-api/rfkill.rst](https://www.kernel.org/doc/html/v6.18/driver-api/rfkill.html) for details.
