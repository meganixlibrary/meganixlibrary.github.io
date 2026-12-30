---
title: "TUXEDO InfinityBook S 14 v5"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/TUXEDO_InfinityBook_S_14_v5"
license: "GFDL-1.3-or-later"
categories: ["TUXEDO"]
revision: 831234
updated: "2025-04-05"
---

# TUXEDO InfinityBook S 14 v5

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| GPU |  | Yes |
| Wireless |  | Yes |
| Bluetooth |  | Yes |
| Audio |  | Yes |
| Touchpad |  | Yes |
| Card Reader |  | Yes |
| Webcam |  | Yes |
| IR Camera |  | Yes |

## Video

See [Intel Graphics](Intel_graphics.md#installation) and [Hardware Acceleration](Hardware_video_acceleration.md)

## Audio

If the Headphone Jack Audio not working it can be fixed by create the following file:

`/etc/modprobe.d/headphonejack.conf`
```
options snd_hda_intel model=headset-mode-no-hp-mic
```

## Function keys

The most `Fn` function keys work out of the box. For the `Fn` function keys `F10`, `F11` and `F12` the following must be set as [kernel parameter](Kernel_parameters.md). If [tuxedo-drivers-dkms](https://aur.archlinux.org/packages/tuxedo-drivers-dkms/) (AUR) is installed this is not necessary.

```
acpi_os_name=Linux acpi_osi=
```

## TUXEDO Control Center

See [TUXEDO InfinityBook Pro 15v4#TUXEDO Control Center](TUXEDO_InfinityBook_Pro_15v4.md#tuxedo-control-center).

## Power Management

### Suspend

See [Power management/Suspend and hibernate#Changing suspend method](Power_management/Suspend_and_hibernate.md#changing-suspend-method).

Read more at the help page from TUXEDO: <https://www.tuxedocomputers.com/en/Infos/Help-Support/Instructions/Fine-tuning-of-power-management-with-suspend-standby.tuxedo>.

### Undervolting

> **Warning:** Unfortunately there are problems with Comet Lake U CPUs and Undervolting. It ***may*** happen that the system "freezes" with activated Undervolting.

With the TUXEDO Premium BIOS you can undervolt the CPU over the BIOS. You can switch between `-10mV` and `-100mV`. The selectable values are not dangerous, but test it in small steps. So try `-60mV`, if it is stable you can try `-70mV` and so on You also can use [intel-undervolt](https://archlinux.org/packages/?name=intel-undervolt). Read [Undervolting CPU](Undervolting_CPU.md) for more Informations.\
As default `-0mV` is pre-selected. You can change the value over the BIOS under ***Setup Utility > Advanced > Advanced Chipset Control > BIOS-controlled Undervolting***.

### BIOS Performance Profiles

With the TUXEDO Premium BIOS you can select one of four Performance Profiles. As default the `Entertainment` is pre-selected.

- Quiet
- Power Saving
- Entertainment
- Performance

You can change the Profile over the BIOS under ***Setup Utility > Advanced > Advanced Chipset Control > Performance Profile Select***.\
More informations can found at the help page from TUXEDO [\[1\]](https://www.tuxedocomputers.com/en/Infos/Help-Support/Instructions/Premium-BIOS-BIOS-Performance-Profiles.tuxedo)
