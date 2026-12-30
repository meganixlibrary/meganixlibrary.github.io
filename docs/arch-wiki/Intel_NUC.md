---
title: "Intel NUC"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Intel_NUC"
license: "GFDL-1.3-or-later"
categories: ["Mainboards and BIOS"]
revision: 855324
updated: "2025-12-06"
---

# Intel NUC

[Next Unit of Computing (NUC)](https://en.wikipedia.org/wiki/Next_Unit_of_Computing) is a small-form-factor (SFF) PC designed by Intel and is based on soldered-on low-power Celeron, Pentium, i3, i5 and i7 CPUs. Its motherboard measures 4 × 4 inches (10.16 × 10.16 cm).

The barebone kits consist of the board, in a plastic case with a fan, an external power supply and VESA mounting plate. Intel does offer for sale just the NUC motherboards, which have a built-in CPU, although (as of 2013) the price of a NUC motherboard is very close to the corresponding cased kit; third-party cases for the NUC boards are also available.

## Installation

Follow usual [installation guide](https://wiki.archlinux.org/title/Installation_guide) procedures.

It is highly recommended to update the board BIOS prior to installation. See [official Intel BIOS update instructions](https://www-ssl.intel.com/content/www/us/en/support/boards-and-kits/000005636.html) for details.

> **Note:** Prior to BIOS update, review the community response to the latest BIOS version compatability with the specific NUC model, as some versions are known to cause new regressions.

### NVMe

Intel NUCs support NVMe drives connected to the PCIe M.2 connector. See [Solid State Drives/NVMe](Solid_state_drive/NVMe.md).

> **Tip:** If supported by the NVMe and/or other devices connected to the PCIe-slot, you may want to **enable** *Native ACPI OS PCIe Support* in the *Power* section to allow power saving and possible cooling the device in idle.

### Graphics

Most NUCs use integrated [Intel graphics](Intel_graphics.md). See [Hardware video acceleration](Hardware_video_acceleration.md) to use it on supported NUC models.

### Wireless

Most NUC wireless adapters should work out of the box. Make sure relevant firmware is loaded. See [Wireless network configuration#iwlwifi](Network_configuration/Wireless/troubleshooting-drivers-and-firmware.md#iwlwifi) for details.

### LEDs

Some NUCs have LEDs which can be controlled by software by installing the kernel driver [intel_nuc_led-nuc8-dkms-git](https://aur.archlinux.org/packages/intel_nuc_led-nuc8-dkms-git/) (AUR) or [intel_nuc_led](https://github.com/tvision-insights/intel_nuc_led). To use this, Software Control must be enabled in the BIOS *Power* settings.

## Performance

### Boot

Fastest boot times are achieved with [UEFI](Unified_Extensible_Firmware_Interface.md) boot and disabling legacy boot in the BIOS settings.

### 4K

If you want to use 4K graphic output, open the BIOS settings and set *Devices and Peripherals > Video > IGD Minimum Memory* to 512 MB and *IGD Aperture Size* to 1024 MB.

## Power management

It is possible to reduce power usage, see [TLP](TLP.md) and [Powertop](Powertop.md).

## Troubleshooting

### Hades Canyon NUC - no external microphones

External microphones being plugged into the front or back 3.5mm jack may not appear in PulseAudio (only the Internal Microphone array will be used).

To fix this, use `model=dell-headset-multi` as explained in [Advanced Linux Sound Architecture/Troubleshooting#Wrong model autodetection](Advanced_Linux_Sound_Architecture/Troubleshooting.md#wrong-model-autodetection).

Reboot the device, and three new input devices should be listed under Input Devices, Built-in Audio Analog Stereo - Internal Microphone, Headset Microphone, and Microphone.

### TPM

The Intel specifications for some NUC devices indicate that TPM is unavailable. However, those devices are often capable of TPM 2.0 features through a firmware-based implementation called [Intel PTT](https://www.intel.com/content/www/us/en/support/articles/000007452/intel-nuc.html). Storing and retrieving values works as one would expect from a TPM chip.

### Poweroff

After issuing a shutdown, the NUC might remain in some state which is not completely shut down, as indicated by a remaining blue power LED. In this case it is necessary to power off the unit by holding the power button for a few seconds.

The workaround for this issue is to disable all wake-on-CIR (infrared sensor) options in the BIOS. In some cases it might be required to disable the CIR sensor completely to fix the issue.

### iSCSI boot

Following the procedure outlined in [iSCSI/Boot](ISCSI/Boot.md).

Chroot into the iSCSI target root, and modify these two configuration files:

`/etc/initcpio/install/iscsi`
```
build () {
        map add_module iscsi_tcp iscsi_ibft libiscsi libiscsi_tcp scsi_transport_iscsi crc32c e1000e
        add_checked_modules "/drivers/net"
        add_binary iscsistart
        add_runscript
}

help () {
cat <<HELPEOF
        This hook allows you to boot from an iSCSI target.
HELPEOF
}
```

`/etc/initcpio/hooks/iscsi`
```
run_hook () {
        modprobe iscsi_tcp
        modprobe e1000e
        msg "Mounting iSCSI target"
        iscsistart -i INITIATOR_NAME -t TARGET_NAME -g 1 -a PORTAL_IP_ADDRESS -d 1
}
```

Then, [regenerate the initramfs](Mkinitcpio.md#image-creation-and-activation).

## See also

- [Official Intel NUC Support Community](https://communities.intel.com/community/tech/nuc)
