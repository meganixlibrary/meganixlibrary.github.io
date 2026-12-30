---
title: "Lenovo ThinkPad T14/T14s (Intel) Gen 1"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Lenovo_ThinkPad_T14/T14s_(Intel)_Gen_1"
license: "GFDL-1.3-or-later"
categories: ["Lenovo"]
revision: 867507
updated: "2026-02-27"
---

# Lenovo ThinkPad T14/T14s (Intel) Gen 1

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| Touchpad |  | Yes |
| TrackPoint |  | Yes |
| Touchscreen |  | Yes |
| GPU |  | Yes |
| Webcam |  | Yes |
| Bluetooth |  | Yes |
| Audio |  | Yes |
| Wireless |  | Yes |
| Mobile broadband |  | Untested |
| Fingerprint reader |  | Yes |
| Smartcard reader |  | Yes |

This article covers the installation and configuration of Arch Linux on a Lenovo ThinkPad T14/T14s (Intel) Gen 1 [laptop](../Laptop.md).

## Firmware

### Secure Boot

Deleting [Secure Boot](../Unified_Extensible_Firmware_Interface/Secure_Boot.md) keys and installing your own keys (for example by using [KeyTool](../Unified_Extensible_Firmware_Interface/Secure_Boot/implementing-secure-boot.md#using-keytool)) can brick the device on older firmware. This is a problem that is similar to one which [has been reported on some other Lenovo laptops](https://forums.lenovo.com/t5/ThinkPad-X-Series-Laptops/BIOS-BUG-X1C7-quot-Configuration-changed-restart-system-quot-loop-after-enrolled-my-own-secureboot-key/m-p/4607484) and is likely due to a faulty firmware. This has since been fixed. **You must update your device firmware if you plan on enrolling secure boot keys through automated tools or you risk bricking your device. The only way to repair it is by replacing the mainboard of the device.**

## Power modes

> **Warning:** BEWARE OF POSSIBLE SKIN BURNS, THE DEVICE GOES BEYOND 75 C IN POWER MODE. Some Thinkpad laptops has a "lap mode" detection, used to throttle the device if it detects that you are using it in your lap, which is not something that is implemented for Linux, there is not anything that will detect that the laptop is in your lap and throttle the device. See [\[1\]](https://web.archive.org/web/20190926163900/https://forums.lenovo.com/lnv/attachments/lnv/Special_Interest_Linux/13642/1/Linux%20Thermal%20throttling.pdf)

> **This article or section is a candidate for merging with [Laptop/Lenovo#Lenovo](../Laptop/Lenovo/lenovo.md).** **Notes:** This is shared across multiple models and should be put on the generic page instead of duplicated for every model. (Discuss in [Talk:Lenovo ThinkPad T14/T14s (Intel) Gen 1](https://wiki.archlinux.org/title/Talk:Lenovo_ThinkPad_T14/T14s_%28Intel%29_Gen_1))

Lenovo Vantage software manages 3 power modes in Windows with Intel DPTF, they are managed through [acpi](../ACPI_modules.md) calls:

- economy
- balanced
- performance

This can be managed graphically or in the command line with [power-profiles-daemon](https://archlinux.org/packages/?name=power-profiles-daemon).

If you do not enable the performance mode, the **GPU will throttle at 57 C and the CPU Mhz will be throttled too**. Which makes applications stutter. So far, in a desk, using the performance mode while connected to the power supply was not a problem.

You may wish to set ACPI calls manually, for the ThinkPad T14 Intel, the ACPI calls are as follows:

|  |  |
|---|---|
| economy | \\\_SB.PCI0.LPCB.EC.\_Q6F |
| balanced | \\\_SB.PCI0.LPCB.EC.\_Q6E |
| performance | \\\_SB.PCI0.LPCB.EC.\_Q6D |

To enable ACPI method calls through `/proc/acpi/call`, install the [acpi_call](https://archlinux.org/packages/?name=acpi_call) kernel module. Install [acpi_call-lts](https://archlinux.org/packages/?name=acpi_call-lts) if you are using [linux-lts](https://archlinux.org/packages/?name=linux-lts).

> **Tip:** Alternatively, install [acpi_call-dkms](https://archlinux.org/packages/?name=acpi_call-dkms) for [Dynamic Kernel Module Support](../Dynamic_Kernel_Module_Support.md) (DKMS).

Then call one of the ACPI methods above to enable a power mode. For example, run the following command to enable performance mode:

```
# echo '\_SB.PCI0.LPCB.EC._Q6D' > /proc/acpi/call
```

The result of the call can be determined by examining the contents of `/proc/acpi/call`. A successful call for the previous method is indicated by the following output:

`# cat /proc/acpi/call; printf '\n'`
```
0x8012b01
```

You can check what is the throttling temperature in Celsius for the [NVIDIA](../NVIDIA.md) GPU if you want to make sure, note that you need the [nvidia-settings](https://archlinux.org/packages/?name=nvidia-settings) package installed:

```
$ nvidia-settings -q GPUMaxOperatingTempThreshold
```

An output of `87C` or `75C` means it is in performance mode.

## Intel Turbo Boost

Check that Intel® Turbo Boost Technology 2.0 is enabled using

```
$ cat /sys/devices/system/cpu/intel_pstate/no_turbo
```

An output of 1 means it is not enabled, so you will have to reset your BIOS to defaults. After doing that, running the command again should print 0. You should be able to see your CPU boosting way higher.

## Suspend

S3 suspend works, optionally you can set the *Config > Power > Sleep* to Linux in bios.

## Smartcard reader

Tested and confirmed to work with integrated Smart card reader *Alcor Micro AU9540*. Follow [Lenovo ThinkPad T14s (AMD) Gen 1#Smartcard reader](../Lenovo_ThinkPad_T14s_(AMD)_Gen_1.md#smartcard-reader). Smart card must be inserted with the chip facing upwards.

## Audio

This laptop requires [Sound Open Firmware](../Advanced_Linux_Sound_Architecture.md#firmware) in order for the soundcard to work.

## See also

### T14 links

- [Product Specifications Reference (PSREF)](https://psref.lenovo.com/syspool/Sys/PDF/ThinkPad/ThinkPad_T14_Gen_1_Intel/ThinkPad_T14_Gen_1_Intel_Spec.pdf)
- [Hardware maintenance manual](https://download.lenovo.com/pccbbs/mobiles_pdf/t14_gen1_p14s_gen1_hmm_en.pdf)
- [User guide](https://download.lenovo.com/pccbbs/mobiles_pdf/t14_t15_p14s_p15s_ug_en.pdf)
- <https://ubuntu.com/certified/202005-27918>

### T14s links

- [Product Specifications Reference (PSREF)](https://psref.lenovo.com/syspool/Sys/PDF/ThinkPad/ThinkPad_T14s_Gen_1_Intel/ThinkPad_T14s_Gen_1_Intel_Spec.pdf)
- [Hardware maintenance manual](https://download.lenovo.com/pccbbs/mobiles_pdf/t14s_gen1_x13_gen1_hmm_en.pdf)
- [User guide](https://download.lenovo.com/pccbbs/mobiles_pdf/t14s_gen_x13_gen1_ug_en.pdf)
- <https://ubuntu.com/certified/202004-27845>
