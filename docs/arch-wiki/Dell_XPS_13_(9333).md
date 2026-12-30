---
title: "Dell XPS 13 (9333)"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Dell_XPS_13_(9333)"
license: "GFDL-1.3-or-later"
categories: ["Dell"]
revision: 822886
updated: "2024-12-13"
---

# Dell XPS 13 (9333)

## Installation

Installation largely runs smoothly. See below for potential problems.

### Booting the install media

#### BIOS and USB drives

It is possible to boot a EFI Arch image. However the XPS' BIOS (tested with BIOS version A04 / XPS 13 9333 circa early 2014) will print "operation system not found" \[sic\] when using a GPT formatted USB drive. Hence a dd-copied bit-for-bit image of the arch dual ISO will not boot. A workaround is to format the USB drive to VFAT with a bootable MBR as described in [USB flash installation medium#BIOS and UEFI](USB_flash_installation_medium.md#bios-and-uefi). This still allows you to boot in EFI mode (just press `F12` during boot - you should find that even after disabling all legacy boot options you can select the arch EFI image) and continue with the install.

You may need to use *dosfslabel* (from [dosfstools](https://archlinux.org/packages/?name=dosfstools)) to give the USB drive FAT partition a label that is searched for on boot by the arch ISO (e.g. `dosfslabel /dev/sdX1 ARCH_201408`) in order for the partition to be mounted properly.

#### Screen corruption

If the screen corrupts, append *nomodeset* to the kernel parameters. There may be issues with the cord of the external optical drive, possibly specific to the device.

### Partitioning

On recent Haswell editions, a full new [GPT](Partitioning.md#guid-partition-table) and ESP work correctly with no boot problems. Remember to swap the system into full EFI boot in the 'BIOS'.

On older XPS 13 models there is an MBR with all four partitions already used. Additionally, if you delete any of the partitions, **the boot process will break.** Therefore, a dual-boot with Windows is impossible on this machine, although only Arch is probably fine. One solution could be [booting from a permanent USB installation](https://wiki.archlinux.org/title/Install_Arch_Linux_on_a_removable_medium). However, this has caveats too. See the [#BIOS and USB drives](Dell_XPS_13_(9333).md#bios-and-usb-drives).

## Post-installation

### No sound from headphone out

The [kernel module](Kernel_module.md) `snd-hda-intel` is loaded automatically, but the model auto-detection seems to leave the system with a non-functional headphone out - there is no sound when headphones are inserted although they are detected and the speakers work. Use `model=dell-headset-multi` as explained in [Advanced Linux Sound Architecture/Troubleshooting#Wrong model autodetection](Advanced_Linux_Sound_Architecture/Troubleshooting.md#wrong-model-autodetection).

### No sound from built-in speakers

The HDMI output is occasionally detected as the default soundcard on the Haswell XPS 13. Since both use snd-hda-intel we need to specify the vid and pid of each card. To do this, run `lspci -nn | grep -i audio` - the last set of numbers in braces is the vid and pid of each card.

Add this to your alsa-base.conf file in modprobe.d:

`/etc/modprobe.d/alsa-base.conf`
```
# Intel Corporation Haswell-ULT HD Audio Controller
options snd-hda-intel index=0 model=auto vid=8086 pid=0a0c
# Intel Corporation 8 Series HD Audio Controller
options snd-hda-intel index=1 model=auto vid=8086 pid=9c20
```

### Turn off beep sound

See [PC speaker#Disabling the PC speaker](PC_speaker.md#disabling-the-pc-speaker).
