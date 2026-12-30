---
title: "TUXEDO InfinityBook Pro 15v4"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/TUXEDO_InfinityBook_Pro_15v4"
license: "GFDL-1.3-or-later"
categories: ["TUXEDO"]
revision: 831233
updated: "2025-04-05"
---

# TUXEDO InfinityBook Pro 15v4

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| GPU |  | Yes |
| Ethernet |  | Yes |
| Wireless |  | Yes |
| Bluetooth |  | Yes |
| Audio |  | Yes |
| Touchpad |  | Yes |
| Card Reader |  | Yes |
| Webcam |  | Yes |
| IR Camera |  | Yes |
| Thunderbolt 3 |  | Yes |
| Fingerprint sensor |  | No |

## Configuration

### Video

#### Drivers

See [Intel graphics#Installation](Intel_graphics.md#installation) and [Hardware video acceleration](Hardware_video_acceleration.md)

### Function keys

The most `Fn` function keys work out of the box. For the `Fn` function keys `F10`, `F11` and `F12` the following must be set as [kernel parameter](Kernel_parameters.md). If [tuxedo-drivers-dkms](https://aur.archlinux.org/packages/tuxedo-drivers-dkms/) (AUR) is installed this is not necessary.

```
acpi_os_name=Linux acpi_osi=
```

### Keyboard backlight

TUXEDO Computers provides a driver for their models with RGB keyboard. TUXEDO Keyboard can be installed manually from [source](https://github.com/tuxedocomputers/tuxedo-keyboard) or you use [tuxedo-drivers-dkms](https://aur.archlinux.org/packages/tuxedo-drivers-dkms/) (AUR)

### TUXEDO Control Center

TUXEDO Computers provides their own control center, TUXEDO Control Center (TCC), "to help you control performance, energy, fan and comfort settings". Install the [tuxedo-control-center-bin](https://aur.archlinux.org/packages/tuxedo-control-center-bin/) (AUR) package.

## Power management

### Suspend

See [Power management/Suspend and hibernate#Changing suspend method](Power_management/Suspend_and_hibernate.md#changing-suspend-method).

Read more at the help page from TUXEDO [\[1\]](https://www.tuxedocomputers.com/en/Infos/Help-Support/Instructions/Fine-tuning-of-power-management-with-suspend-standby.tuxedo).

### Undervolting

With the TUXEDO Premium BIOS you can undervolt the CPU over the BIOS. You can switch between `-10mV` and `-100mV`. The selectable values are not dangerous, but test it in small steps. So try `-60mV`, if it is stable you can try `-70mV` and so on You also can use [intel-undervolt](https://archlinux.org/packages/?name=intel-undervolt). Read [Undervolting CPU](Undervolting_CPU.md) for more Informations.

By default `-50mV` is pre-selected. You can change the value over the BIOS under *Setup Utility > Advanced > Advanced Chipset Control > BIOS-controlled Undervolting*.

### BIOS Performance Profiles

With the TUXEDO Premium BIOS you can select one of four Performance Profiles. By default *Entertainment* is pre-selected.

- Quiet
- Power Saving
- Entertainment
- Performance

You can change the Profile over the BIOS under *Setup Utility > Advanced > Advanced Chipset Control > Performance Profile Select*.

More informations can found at the help page from TUXEDO [\[2\]](https://www.tuxedocomputers.com/en/Infos/Help-Support/Instructions/Premium-BIOS-BIOS-Performance-Profiles.tuxedo)

### Thunderbolt

The integrated Thunderbolt Controller will only shown up when a Thunderbolt device is connected or if you manually [force Thunderbolt power](Thunderbolt.md#forcing-power).
