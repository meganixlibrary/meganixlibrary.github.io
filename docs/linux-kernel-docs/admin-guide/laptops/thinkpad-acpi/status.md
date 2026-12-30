---
title: "ThinkPad ACPI Extras Driver: Status"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/laptops/thinkpad-acpi.html#status"
license: "GPL-2.0-only"
part_of: "admin-guide/laptops/thinkpad-acpi.md"
---

# ThinkPad ACPI Extras Driver: Status

The features currently supported are the following (see below for detailed description):

> - Fn key combinations
> - Bluetooth enable and disable
> - video output switching, expansion control
> - ThinkLight on and off
> - CMOS/UCMS control
> - LED control
> - ACPI sounds
> - temperature sensors
> - Experimental: embedded controller register dump
> - LCD brightness control
> - Volume control
> - Fan control and monitoring: fan speed, fan enable/disable
> - WAN enable and disable
> - UWB enable and disable
> - LCD Shadow (PrivacyGuard) enable and disable
> - Lap mode sensor
> - Setting keyboard language
> - WWAN Antenna type
> - Auxmac

A compatibility table by model and feature is maintained on the web site, <http://ibm-acpi.sf.net/>. I appreciate any success or failure reports, especially if they add to or correct the compatibility table. Please include the following information in your report:

> - ThinkPad model name
> - a copy of your ACPI tables, using the "acpidump" utility
> - a copy of the output of dmidecode, with serial numbers and UUIDs masked off
> - which driver features work and which don't
> - the observed behavior of non-working features

Any other comments or patches are also more than welcome.
