---
title: "ThinkPad ACPI Extras Driver: EXPERIMENTAL: Embedded controller register dump"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/laptops/thinkpad-acpi.html#experimental-embedded-controller-register-dump"
license: "GPL-2.0-only"
part_of: "admin-guide/laptops/thinkpad-acpi.md"
---

# ThinkPad ACPI Extras Driver: EXPERIMENTAL: Embedded controller register dump

This feature is not included in the thinkpad driver anymore. Instead the EC can be accessed through /sys/kernel/debug/ec with a userspace tool which can be found here: <ftp://ftp.suse.com/pub/people/trenn/sources/ec>

Use it to determine the register holding the fan speed on some models. To do that, do the following:

> - make sure the battery is fully charged
> - make sure the fan is running
> - use above mentioned tool to read out the EC

Often fan and temperature values vary between readings. Since temperatures don't change vary fast, you can take several quick dumps to eliminate them.

You can use a similar method to figure out the meaning of other embedded controller registers - e.g. make sure nothing else changes except the charging or discharging battery to determine which registers contain the current battery capacity, etc. If you experiment with this, do send me your results (including some complete dumps with a description of the conditions when they were taken.)
