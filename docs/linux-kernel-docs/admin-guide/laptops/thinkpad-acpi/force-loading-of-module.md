---
title: "ThinkPad ACPI Extras Driver: Force loading of module"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/laptops/thinkpad-acpi.html#force-loading-of-module"
license: "GPL-2.0-only"
part_of: "admin-guide/laptops/thinkpad-acpi.md"
---

# ThinkPad ACPI Extras Driver: Force loading of module

If thinkpad-acpi refuses to detect your ThinkPad, you can try to specify the module parameter force_load=1. Regardless of whether this works or not, please contact <ibm-acpi-devel@lists.sourceforge.net> with a report.

## Sysfs interface changelog

|  |  |
|----|----|
| 0x000100: | Initial sysfs support, as a single platform driver and device. |
| 0x000200: | Hot key support for 32 hot keys, and radio slider switch support. |
| 0x010000: | Hot keys are now handled by default over the input layer, the radio switch generates input event EV_RADIO, and the driver enables hot key handling by default in the firmware. |
| 0x020000: | ABI fix: added a separate hwmon platform device and driver, which must be located by name (thinkpad) and the hwmon class for libsensors4 (lm-sensors 3) compatibility. Moved all hwmon attributes to this new platform device. |
| 0x020100: | Marker for thinkpad-acpi with hot key NVRAM polling support. If you must, use it to know you should not start a userspace NVRAM poller (allows to detect when NVRAM is compiled out by the user because it is unneeded/undesired in the first place). |
| 0x020101: | Marker for thinkpad-acpi with hot key NVRAM polling and proper hotkey_mask semantics (version 8 of the NVRAM polling patch). Some development snapshots of 0.18 had an earlier version that did strange things to hotkey_mask. |
| 0x020200: | Add poll()/select() support to the following attributes: hotkey_radio_sw, wakeup_hotunplug_complete, wakeup_reason |
| 0x020300: | hotkey enable/disable support removed, attributes hotkey_bios_enabled and hotkey_enable deprecated and marked for removal. |
| 0x020400: | Marker for 16 LEDs support. Also, LEDs that are known to not exist in a given model are not registered with the LED sysfs class anymore. |
| 0x020500: | Updated hotkey driver, hotkey_mask is always available and it is always able to disable hot keys. Very old thinkpads are properly supported. hotkey_bios_mask is deprecated and marked for removal. |
| 0x020600: | Marker for backlight change event support. |
| 0x020700: | Support for mute-only mixers. Volume control in read-only mode by default. Marker for ALSA mixer support. |
| 0x030000: | Thermal and fan sysfs attributes were moved to the hwmon device instead of being attached to the backing platform device. |
