---
title: "The kernel's command-line parameters: i2c_touchscreen_props="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=i2c_touchscreen_props%3D,-%5BHW%2CACPI%2CX86%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: i2c_touchscreen_props=

```
i2c_touchscreen_props= [HW,ACPI,X86]
                Set device-properties for ACPI-enumerated I2C-attached
                touchscreen, to e.g. fix coordinates of upside-down
                mounted touchscreens. If you need this option please
                submit a drivers/platform/x86/touchscreen_dmi.c patch
                adding a DMI quirk for this.

                Format:
                <ACPI_HW_ID>:<prop_name>=<val>[:prop_name=val][:...]
                Where <val> is one of:
                Omit "=<val>" entirely  Set a boolean device-property
                Unsigned number         Set a u32 device-property
                Anything else           Set a string device-property

                Examples (split over multiple lines):
                i2c_touchscreen_props=GDIX1001:touchscreen-inverted-x:
                touchscreen-inverted-y

                i2c_touchscreen_props=MSSL1680:touchscreen-size-x=1920:
                touchscreen-size-y=1080:touchscreen-inverted-y:
                firmware-name=gsl1680-vendor-model.fw:silead,home-button
```
