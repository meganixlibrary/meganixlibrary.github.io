---
title: "Acer Swift 5"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Acer_Swift_5"
license: "GFDL-1.3-or-later"
categories: ["Acer"]
revision: 830885
updated: "2025-04-05"
---

# Acer Swift 5

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| GPU |  | Yes |
| Wireless |  | Yes |
| Bluetooth |  | Yes |
| Audio |  | Yes |
| Touchpad |  | Yes |
| TouchScreen |  | Yes |
| Camera |  | Yes |
| Fingerprint scanner |  | No |

General info about the **Acer Swift 5 SF515-51T** laptop. Everything pretty much works out of the box, follow standard documentation for details.

## Disabling UEFI Secure Boot

To disable [Secure Boot](Unified_Extensible_Firmware_Interface/Secure_Boot.md), set the [supervisor password](https://community.acer.com/en/kb/articles/4158-remove-a-bios-password) in the BIOS settings. Then you should be able to disable Secure Boot and boot Arch.

## Changing SATA mode to AHCI

To change SATA mode to AHCI, in BIOS settings navigate to the Main tab. If you do not see `SATA Mode` settings press `Ctrl+s` and navigate tabs forwards and backward. `SATA Mode` option should now appear.

## Configuration

### Kernel boot parameters

The following parameters can be added to boot arguments as explained in [Kernel parameters](Kernel_parameters.md):

- `acpi_backlight=video` to enable backlight setting from keyboard function keys
- `acpi_osi=Linux` to enable multimedia special function keys
- `pci=nocrs` to discard pci ACPI informations, may fix boot problems
- `i915.enable_fbc=1` to enable framebuffer compression (power saving)
- `snd_rn_pci_acp3x.dmic_acpi_check` to enable internal microphones
- `usbcore.quirks=2386:433b:bk` to enable touchscreen (`2386:433b` is the ID for the touchscreen from `lsusb`)

### Kernel modules parameters

In kernels after linux-5.10, audio with SOF (Sound Open Firmware) from Intel is fully working (speakers, jack, internal and external mics) with the following setup:

`/etc/modprobe.d/swift5.conf`
```
options snd_sof_intel_hda_common hda_model=alc255-acer
```

## See also

- [SF515-51T](https://www.acer.com/us-en/support?search=SF515-51T&filter=global_download)
- [notebook check](https://www.notebookcheck.net/Acer-Swift-5-SF515-51T-i7-8565U-SSD-FHD-Laptop-Review.406346.0.html) Laptop review
- [ThinkPad X1](Lenovo_ThinkPad_X1_Carbon_(Gen_7).md#audio) Intel SOF Audio notes
