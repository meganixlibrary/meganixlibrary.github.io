---
title: "ThinkPad ACPI Extras Driver: Temperature sensors"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/laptops/thinkpad-acpi.html#temperature-sensors"
license: "GPL-2.0-only"
part_of: "admin-guide/laptops/thinkpad-acpi.md"
---

# ThinkPad ACPI Extras Driver: Temperature sensors

procfs: /proc/acpi/ibm/thermal

sysfs device attributes: (hwmon "thinkpad") temp\*\_input

Most ThinkPads include six or more separate temperature sensors but only expose the CPU temperature through the standard ACPI methods. This feature shows readings from up to eight different sensors on older ThinkPads, and up to sixteen different sensors on newer ThinkPads.

For example, on the X40, a typical output may be:

- **temperatures:**

  42 42 45 41 36 -128 33 -128

On the T43/p, a typical output may be:

- **temperatures:**

  48 48 36 52 38 -128 31 -128 48 52 48 -128 -128 -128 -128 -128

The mapping of thermal sensors to physical locations varies depending on system-board model (and thus, on ThinkPad model).

<https://thinkwiki.org/wiki/Thermal_Sensors> is a public wiki page that tries to track down these locations for various models.

Most (newer?) models seem to follow this pattern:

- 1: CPU
- 2: (depends on model)
- 3: (depends on model)
- 4: GPU
- 5: Main battery: main sensor
- 6: Bay battery: main sensor
- 7: Main battery: secondary sensor
- 8: Bay battery: secondary sensor
- 9-15: (depends on model)

For the R51 (source: Thomas Gruber):

- 2: Mini-PCI
- 3: Internal HDD

For the T43, T43/p (source: Shmidoax/Thinkwiki.org) <https://thinkwiki.org/wiki/Thermal_Sensors#ThinkPad_T43.2C_T43p>

- 2: System board, left side (near PCMCIA slot), reported as HDAPS temp

- 3: PCMCIA slot

- 9: MCH (northbridge) to DRAM Bus

- - **10: Clock-generator, mini-pci card and ICH (southbridge), under Mini-PCI**

    card, under touchpad

- 11: Power regulator, underside of system board, below F2 key

The A31 has a very atypical layout for the thermal sensors (source: Milos Popovic, <https://thinkwiki.org/wiki/Thermal_Sensors#ThinkPad_A31>)

- 1: CPU
- 2: Main Battery: main sensor
- 3: Power Converter
- 4: Bay Battery: main sensor
- 5: MCH (northbridge)
- 6: PCMCIA/ambient
- 7: Main Battery: secondary sensor
- 8: Bay Battery: secondary sensor

## Procfs notes

> Readings from sensors that are not available return -128. No commands can be written to this file.

## Sysfs notes

> Sensors that are not available return the ENXIO error. This status may change at runtime, as there are hotplug thermal sensors, like those inside the batteries and docks.
>
> thinkpad-acpi thermal sensors are reported through the hwmon subsystem, and follow all of the hwmon guidelines at Documentation/hwmon.
