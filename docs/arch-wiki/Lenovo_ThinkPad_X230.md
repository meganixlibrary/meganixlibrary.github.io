---
title: "Lenovo ThinkPad X230"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Lenovo_ThinkPad_X230"
license: "GFDL-1.3-or-later"
categories: ["Lenovo"]
revision: 845916
updated: "2025-09-01"
---

# Lenovo ThinkPad X230

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| Touchpad |  | Yes |
| TrackPoint |  | Yes |
| Keyboard |  | Yes |
| Video | `8086:0166` | Yes |
| Webcam | `04f2:b2ea` | Yes |
| Ethernet | `8086:1502` | Yes |
| Bluetooth | `0a5c:21e6` | Yes |
| SD-card reader | `1180:e823` | Yes, no boot option |
| Audio | `8086:1e20` | Yes |
| Wi-Fi | `8086:0085` | Yes |
| Mobile broadband | `0bdb:1926` | Untested |
| Fingerprint Reader | `147e:2020` | Yes |

## Firmware

[fwupd](Fwupd.md) does not support this device yet.

To update the firmware on the device, get the latest [bootable CD](https://pcsupport.lenovo.com/us/en/products/laptops-and-netbooks/thinkpad-x-series-laptops/thinkpad-x230/downloads/ds029187) and follow the steps in [Flashing BIOS from Linux#Bootable optical disk emulation](Flashing_BIOS_from_Linux.md#bootable-optical-disk-emulation).

## Display

If you experience that your brightness setting is not restored on resume from suspend, then create config:

`/usr/share/X11/xorg.conf.d/20-intel.conf`
```
Section "Device"
Identifier "card0"
Driver "intel"
Option "Backlight" "intel_backlight"
BusID "PCI:0:2:0"
EndSection
```

*HD Graphics 4000* supports external 4K display and audio via display port to HDMI adapter, but requires to add 4K mode manually [\[1\]](https://superuser.com/questions/964703/what-is-the-maximum-display-resolution-on-the-intel-hd-graphics-4000-chipset-on)

## Input devices

### Sound control buttons

> **Note:** Laptop has single TRRS CTIA/Apple 3.5 mm audio jack, see [Advanced Linux Sound Architecture/Troubleshooting#Wrong model autodetection](Advanced_Linux_Sound_Architecture/Troubleshooting.md#wrong-model-autodetection).

The red LED mute indicators light up automatically, if the corresponding channel is *muted* in [alsamixer](Advanced_Linux_Sound_Architecture.md). The easiest way to make buttons work is to install [PulseAudio](PulseAudio.md) and its plugin for your [desktop environment](Desktop_environment.md).

- [GNOME](GNOME.md) - works out of the box
- [Xfce](Xfce.md) - install [pulseaudio](https://archlinux.org/packages/?name=pulseaudio), [xfce4-pulseaudio-plugin](https://archlinux.org/packages/?name=xfce4-pulseaudio-plugin), add plugin to panel and reboot. Additionally [xfce4-pulseaudio-plugin](https://archlinux.org/packages/?name=xfce4-pulseaudio-plugin) uses [pavucontrol](https://archlinux.org/packages/?name=pavucontrol) as mixer and [xfce4-notifyd](https://archlinux.org/packages/?name=xfce4-notifyd) for sound level popups
- Handle ACPI events with [acpid](Acpid.md) the [hard way](https://makandracards.com/makandra/47162-how-to-enable-the-thinkpad-microphone-mute-key-on-ubuntu-16-04). Some functions like `thinkpad-mutemic` are implemented in [thinkpad-scripts](https://aur.archlinux.org/packages/thinkpad-scripts/) (AUR).

### X230T (tablet version)

#### Wacom tablet input

Works out of the box with [xf86-input-wacom](https://archlinux.org/packages/?name=xf86-input-wacom). See [Wacom tablet](Graphics_tablet.md).

#### Multitouch screen for the X230t

Some X230t models have a multitouch screen in addition to the Wacom tablet. Works out of the box with [xf86-input-libinput](https://archlinux.org/packages/?name=xf86-input-libinput).

### Touchpad

> **Warning:** [xf86-input-synaptics](https://archlinux.org/packages/?name=xf86-input-synaptics) is no longer actively updated. If possible, use [libinput](Libinput.md).

Under certain circumstances, the touchpad may behave very jumpily. [Ubuntu Bugtracker](https://bugs.launchpad.net/ubuntu/+source/xserver-xorg-input-synaptics/+bug/1042069/comments/5) offers a solution for this issue. Install [Touchpad Synaptics](Touchpad_Synaptics.md) and create the following file:

`/etc/X11/xorg.conf.d/50-synaptics.conf`
```
Section "InputClass"
        Identifier "touchpad"
        MatchProduct "SynPS/2 Synaptics TouchPad"
        # MatchTag "lenovo_x230_all"
        Driver "synaptics"
        # fix touchpad resolution
        Option "VertResolution" "100"
        Option "HorizResolution" "65"
        # disable synaptics driver pointer acceleration
        Option "MinSpeed" "1"
        Option "MaxSpeed" "1"
        # tweak the X-server pointer acceleration
        Option "AccelerationProfile" "2"
        Option "AdaptiveDeceleration" "16"
        Option "ConstantDeceleration" "16"
        Option "VelocityScale" "20"
        Option "AccelerationNumerator" "30"
        Option "AccelerationDenominator" "10"
        Option "AccelerationThreshold" "10"
	# Disable two fingers right mouse click
	Option "TapButton2" "0"
        Option "HorizHysteresis" "100"
        Option "VertHysteresis" "100"
        # fix touchpad scroll speed
        Option "VertScrollDelta" "500"
        Option "HorizScrollDelta" "500"
EndSection
```

## OpenCL

Thinkpad X230 based on Intel [Ivy Bridge](https://en.wikipedia.org/wiki/Ivy_Bridge_%28microarchitecture%29) (3rd generation) platform which meets [OpenCL](General-purpose_computing_on_graphics_processing_units.md#opencl) 1.2 specification. Unfortunately GPU support in Linux is broken, so [beignet](https://aur.archlinux.org/packages/beignet/) (AUR) and [intel-opencl](https://aur.archlinux.org/packages/intel-opencl/) (AUR) will not work. Use CPU-only [intel-opencl-runtime](https://aur.archlinux.org/packages/intel-opencl-runtime/) (AUR) instead.

OpenCL computation performance differ between CPU and GPU, depending on task. In many cases GPU is preferable. For *Core(TM) i5-3210M* CPU, which incorporates *HD Graphics 4000* GPU:

- GPU `hashcat -m2500 -b -D 2 --force` reports 3095 H/s (checked in Windows)
- CPU `hashcat -m2500 -b -D 1` reports only 2660 H/s, which is the same as no-OpenCL `aircrack-ng -S`

In this example OpenCL does not give any advantage, and it is better to look for other options such as [building native binaries](https://wiki.archlinux.org/title/Makepkg#Building_optimized_binaries) for your system.

## Power saving

Main article: [Power saving](Power_management.md)

### TLP

Users of [TLP](TLP.md) need to pay attention to a hardware bug according to which it is recommended to only use either the upper or lower charging threshold. The following configuration is recommended by the developer of TLP.[\[2\]](https://thinkpad-forum.de/threads/184510-elementary-OS-Thinkpad-X230-einrichten?p=1865345&viewfull=1#post1865345)

`/etc/tlp.conf`
```
START_CHARGE_THRESH_BAT0=67
STOP_CHARGE_THRESH_BAT0=100
```

## UEFI

Laptop incorporates InsydeH2O® UEFI BIOS with classic text interface. It supports [UEFI](Unified_Extensible_Firmware_Interface.md) with [Secure Boot](Unified_Extensible_Firmware_Interface/Secure_Boot.md), UEFI-CSM and Legacy BIOS modes.

### Boot configuration

UEFI boot options can be safely (no bricking) set with [efibootmgr](https://archlinux.org/packages/?name=efibootmgr) or [UEFI Shell](Unified_Extensible_Firmware_Interface.md#uefi-shell) v2 (checked with *BIOS 2.77 (G2ETB7WW) EC 1.15*). Though you can delete *any* boot variable, so be careful!

An [EFI boot stub](EFI_boot_stub.md) on [SSD](Solid_state_drive.md) boots into a [display manager](Display_manager.md) in less than 25 seconds in non-CSM mode. Small [ESP](EFI_system_partition.md) (100 MiB fat32) also supported.

### USB UEFI update

> **Tip:** There are unofficial firmware available, such as [Coreboot](https://doc.coreboot.org/mainboard/#lenovo) or [Heads](https://osresearch.net/) in order to remove hardware whitelists and provide trusted boot.

All official updates, including Windows utility, Bootable CD and documentation can be found [here](https://pcsupport.lenovo.com/gb/en/downloads/ds029187). You can use [geteltorito](https://aur.archlinux.org/packages/geteltorito/) (AUR) to create bootable USB images from the Bootable CD:

```
$ geteltorito.pl g2uj24us.iso > update.img 
# dd bs=512K if=update.img of=/dev/sdX
```

Insert USB stick, reboot and press `F12`, choose your USB. Follow the instructions.

> **Tip:** [Ventoy](Ventoy.md) can also be used to boot ISO image from USB drive

### Trusted Platform Module

Laptop has dedicated [TPM](Trusted_Platform_Module.md) 1.2 chip onboard[\[3\]](https://web.archive.org/web/20221207032222/https://www.st.com/en/secure-mcus/st33tpm12lpc.html)[\[4\]](https://trustedcomputinggroup.org/membership/certification/tpm-certified-products/). It does not looks like it can be upgraded to TPM 2.0. Chip itself disabled by default sometimes, also owner clearing will not appear without *Supervisor password* set:

1. Enter Thinkpad UEFI Setup by pressing `F1`
2. Set *Security > Password > Supervisor password*
3. Set *Security > Security Chip > Security Chip \[Active\]*
4. Save settings by pressing `F10` and reboot
5. **Turn laptop off**, turn on and UEFI option *Security > Security Chip > Clear Security Chip* eventually will appear.

Process described in "ThinkPad X230 and X230i User Guide", *Chapter 4. Security > Setting the security chip*.

## Known issues

- There is a BIOS bug that gets in the way of the boot process with [LUKS](Dm-crypt.md) and full-disk encryption. The user is stuck at the "Loading initial ramdisk" step, and does not see a password prompt to unlock the encrypted device. You can actually enter your password at this step, and boot-up will continue. However, updating the BIOS will resolve this completely. If you are using coreboot as a BIOS replacement, you can fix this issue by adding `'i915'` to the `MODULES` list in `/etc/mkinitcpio.conf` and rebuilding your initrams with `mkinitcipio -p`.
- UEFI option to clear [TPM](Trusted_Platform_Module.md) not working. STM chip datasheet describes physical presence pin, which, probably, can be used as workaround.

## See also

- [Official page](https://pcsupport.lenovo.com/en/en/products/laptops-and-netbooks/thinkpad-x-series-laptops/thinkpad-x230)
- [Datasheet](https://psref.lenovo.com/syspool/Sys/PDF/withdrawnbook/ThinkPad_X230.pdf)
- [Hardware maintenance manual](https://us.download.lenovo.com/ibmdl/pub/pc/pccbbs/mobiles_pdf/x230_x230i_hmm_en_0b48666_01.pdf)
- [ThinkWiki page](https://www.thinkwiki.org/wiki/Category:X230)
- [PCB schematic](https://forum.thinkpads.com/viewtopic.php?t=121522)
- [A Hacker's Ongoing Review for Lenovo ThinkPad X230](https://gist.github.com/bassu/8478346)
- [Installing "Heads" and using TPM](https://web.archive.org/web/20200203220428/http://osresearch.net/Installing-Heads.html)
