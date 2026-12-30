---
title: "Lenovo IdeaPad 3 15alc6 (AMD)"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Lenovo_IdeaPad_3_15alc6_(AMD)"
license: "GFDL-1.3-or-later"
categories: ["Lenovo"]
revision: 881570
updated: "2026-07-16"
---

# Lenovo IdeaPad 3 15alc6 (AMD)

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| Touchpad | PS/2 | Yes |
| Keyboard | PS/2 | Yes |
| GPU | `1002:164c` | Yes |
| Webcam | `04f2:b725` | Yes |
| Bluetooth | `0bda:c123` | Yes |
| SD-card reader | `0bda:0177` | Yes |
| Audio | `1022:15e3` | Yes |
| Wi-Fi | `10ec:c822` | Yes |
| Fingerprint reader | `04f3:0c4b` | No |
| TPM | `1022:15df` | Yes |

## Installation

Before installing, disable [Secure Boot](Unified_Extensible_Firmware_Interface/Secure_Boot.md) in the BIOS. You can access the BIOS by pressing `F2` at the Splash screen. The boot menu can also be accessed by pressing `F12`.

## Power management

### Rapid charge

> **This article or section is a candidate for merging with [Laptop/Lenovo#Lenovo](Laptop/Lenovo/lenovo.md).** **Notes:** This is shared across multiple models and should be put on the generic page instead of duplicated for every model. (Discuss in [Talk:Lenovo IdeaPad 3 15alc6 (AMD)](https://wiki.archlinux.org/title/Talk:Lenovo_IdeaPad_3_15alc6_%28AMD%29))

First install [acpi_call](https://archlinux.org/packages/?name=acpi_call) (or [acpi_call-lts](https://archlinux.org/packages/?name=acpi_call-lts) for LTS kernel, [acpi_call-dkms](https://archlinux.org/packages/?name=acpi_call-dkms) for other [kernels](Kernel.md)) and load the [kernel module](Kernel_module.md):

```
# modprobe acpi_call
```

Turn on:

```
# echo '\_SB.PCI0.LPC0.EC0.VPC0.SBMC 0x07' > /proc/acpi/call
```

Turn off:

```
# echo '\_SB.PCI0.LPC0.EC0.VPC0.SBMC 0x08' > /proc/acpi/call
```

You can also use [batmanager](https://aur.archlinux.org/packages/batmanager/) (AUR) to control both the System Performance, the Battery Conservation mode and Rapid Charge mode through the CLI.

### Battery conservation mode

This device supports [battery conservation mode](Laptop/Lenovo/lenovo.md#battery-conservation-mode).

#### Kernel method

Turn on:

```
# echo 1 > /sys/bus/platform/drivers/ideapad_acpi/VPC2004:00/conservation_mode
```

Turn off:

```
# echo 0 > /sys/bus/platform/drivers/ideapad_acpi/VPC2004:00/conservation_mode
```

#### ACPI method

First install [acpi_call](https://archlinux.org/packages/?name=acpi_call) (or [acpi_call-lts](https://archlinux.org/packages/?name=acpi_call-lts) for LTS kernel, [acpi_call-dkms](https://archlinux.org/packages/?name=acpi_call-dkms) for other [kernels](Kernel.md)) and load the [kernel module](Kernel_module.md):

```
# modprobe acpi_call
```

Turn on:

```
# echo '\_SB.PCI0.LPC0.EC0.VPC0.SBMC 0x03' > /proc/acpi/call
```

To verify your setting run the command below, you should get 1:

```
$ cat /sys/bus/platform/drivers/ideapad_acpi/VPC2004:00/conservation_mode
```

Turn off:

```
# echo '\_SB.PCI0.LPC0.EC0.VPC0.SBMC 0x05' > /proc/acpi/call
```

To verify your setting run the command below, you should get 0:

```
$ cat /sys/bus/platform/drivers/ideapad_acpi/VPC2004:00/conservation_mode
```

### System performance mode

There are 3 modes available: *Intelligent Cooling*, *Extreme Performance* and *Battery Saving*.

If these are not available, you must add the following kernel parameter:

```
ideapad_laptop.allow_v4_dytc=Y
```
