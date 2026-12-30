---
title: "ThinkPad ACPI Extras Driver: Adaptive keyboard"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/laptops/thinkpad-acpi.html#adaptive-keyboard"
license: "GPL-2.0-only"
part_of: "admin-guide/laptops/thinkpad-acpi.md"
---

# ThinkPad ACPI Extras Driver: Adaptive keyboard

sysfs device attribute: adaptive_kbd_mode

This sysfs attribute controls the keyboard "face" that will be shown on the Lenovo X1 Carbon 2nd gen (2014)'s adaptive keyboard. The value can be read and set.

- 0 = Home mode
- 1 = Web-browser mode
- 2 = Web-conference mode
- 3 = Function mode
- 4 = Layflat mode

For more details about which buttons will appear depending on the mode, please review the laptop's user guide: <https://download.lenovo.com/ibmdl/pub/pc/pccbbs/mobiles_pdf/x1carbon_2_ug_en.pdf>
