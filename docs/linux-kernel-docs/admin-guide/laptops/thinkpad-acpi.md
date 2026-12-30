---
title: "ThinkPad ACPI Extras Driver"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/laptops/thinkpad-acpi.html"
license: "GPL-2.0-only"
---

# ThinkPad ACPI Extras Driver

Version 0.25

October 16th, 2013

- Borislav Deianov \<borislav@users.sf.net>
- Henrique de Moraes Holschuh \<hmh@hmh.eng.br>

<http://ibm-acpi.sf.net/>

This is a Linux driver for the IBM and Lenovo ThinkPad laptops. It supports various features of these laptops which are accessible through the ACPI and ACPI EC framework, but not otherwise fully supported by the generic Linux ACPI drivers.

This driver used to be named ibm-acpi until kernel 2.6.21 and release 0.13-20070314. It used to be in the drivers/acpi tree, but it was moved to the drivers/misc tree and renamed to thinkpad-acpi for kernel 2.6.22, and release 0.14. It was moved to drivers/platform/x86 for kernel 2.6.29 and release 0.22.

The driver is named "thinkpad-acpi". In some places, like module names and log messages, "thinkpad_acpi" is used because of userspace issues.

"tpacpi" is used as a shorthand where "thinkpad-acpi" would be too long due to length limitations on some Linux kernel versions.

## Parts of this page

- [Status](thinkpad-acpi/status.md)
- [Installation](thinkpad-acpi/installation.md)
- [Features](thinkpad-acpi/features.md)
- [Driver version](thinkpad-acpi/driver-version.md)
- [Sysfs interface version](thinkpad-acpi/sysfs-interface-version.md)
- [Hot keys](thinkpad-acpi/hot-keys.md)
- [Non hotkey ACPI HKEY event map](thinkpad-acpi/non-hotkey-acpi-hkey-event-map.md)
- [Bluetooth](thinkpad-acpi/bluetooth.md)
- [Video output control -- /proc/acpi/ibm/video](thinkpad-acpi/video-output-control----procacpiibmvideo.md)
- [ThinkLight control](thinkpad-acpi/thinklight-control.md)
- [CMOS/UCMS control](thinkpad-acpi/cmosucms-control.md)
- [LED control](thinkpad-acpi/led-control.md)
- [ACPI sounds -- /proc/acpi/ibm/beep](thinkpad-acpi/acpi-sounds----procacpiibmbeep.md)
- [Temperature sensors](thinkpad-acpi/temperature-sensors.md)
- [EXPERIMENTAL: Embedded controller register dump](thinkpad-acpi/experimental-embedded-controller-register-dump.md)
- [LCD brightness control](thinkpad-acpi/lcd-brightness-control.md)
- [Volume control (Console Audio control)](thinkpad-acpi/volume-control-console-audio-control.md)
- [Fan control and monitoring: fan speed, fan enable/disable](thinkpad-acpi/fan-control-and-monitoring-fan-speed-fan-enabledisable.md)
- [WAN](thinkpad-acpi/wan.md)
- [LCD Shadow control](thinkpad-acpi/lcd-shadow-control.md)
- [DYTC Lapmode sensor](thinkpad-acpi/dytc-lapmode-sensor.md)
- [EXPERIMENTAL: UWB](thinkpad-acpi/experimental-uwb.md)
- [Setting keyboard language](thinkpad-acpi/setting-keyboard-language.md)
- [WWAN Antenna type](thinkpad-acpi/wwan-antenna-type.md)
- [Auxmac](thinkpad-acpi/auxmac.md)
- [Adaptive keyboard](thinkpad-acpi/adaptive-keyboard.md)
- [Battery charge control](thinkpad-acpi/battery-charge-control.md)
- [Multiple Commands, Module Parameters](thinkpad-acpi/multiple-commands-module-parameters.md)
- [Enabling debugging output](thinkpad-acpi/enabling-debugging-output.md)
- [Force loading of module](thinkpad-acpi/force-loading-of-module.md)
