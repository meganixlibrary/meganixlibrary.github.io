---
title: "Laptop/Lenovo: Troubleshooting"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Laptop/Lenovo#Troubleshooting"
license: "GFDL-1.3-or-later"
aliases: ["Lenovo", "Lenovo IdeaPad S400 Touch", "Lenovo ThinkPad Edge E335", "Lenovo ThinkPad X260", "ThinkPad"]
categories: ["Lenovo"]
revision: 887019
updated: "2026-10-06"
part_of: "Laptop/Lenovo.md"
---

# Laptop/Lenovo: Troubleshooting

## UEFI boot entries are not persistent

On some recent Lenovo ThinkPads (e.g. T16 Gen 2, AMD), custom UEFI boot entries created with [efibootmgr(8)](https://man.archlinux.org/man/efibootmgr.8) may disappear after reboot, with the firmware restoring only *Windows Boot Manager* and Lenovo entries (*Diagnostics*, *PXE*, *Recovery*, etc.).

Disabling the UEFI option *Restart > OS Optimized Defaults* prevents this behavior and allows custom boot entries such as [systemd-boot](../../Systemd-boot.md) to persist.

## Thinkpad E440

To resolve the touchpad not working after waking from suspend, create the following systemd unit:

`/etc/systemd/system/touchpad-after-wake-fix.service`
```
[Unit]
Description=Run command on resume
After=suspend.target

[Service]
User=root
Type=simple
ExecStart=/bin/bash -c "rmmod rmi_smbus && modprobe rmi_smbus"

[Install]
WantedBy=suspend.target
```

And then [enable/start](../../Help/Reading.md#control-of-systemd-units) `touchpad-after-wake-fix.service`.

## ThinkPad E485

Missing IVRS map in ACPI Table, add `amd_iommu=pt ivrs_ioapic[32]=00:14.0` in [kernel parameters](../../Kernel_parameters.md).

In order to get X to work correctly, add `iommu=soft` in [kernel parameters](../../Kernel_parameters.md) (Linux 4.20 only). On Linux 5.2, add `iommu=pt` to prevent render artifacts on X.

In order to get microsd (SDHCI) working, `echo 'options sdhci debug_quirks2="0x8000"' > /etc/modprobe.d/sdhci.conf` and change module load order `MODULES=(sdhci sdhci_pci)` in `/etc/mkinitcpio.conf` (line 7). Do not forget to run `mkinitcpio -p linux` afterwards.

If Wi-Fi does not work on RTL8822BE adapter models, create a file `/etc/modprobe.d/wifi.conf` and add the following lines:

`/etc/modprobe.d/wifi.conf`
```
blacklist rtw_pci
blacklist rtwpci
```

Then, install [rtw88-dkms-git](https://aur.archlinux.org/packages/rtw88-dkms-git/) (AUR) and reboot.

## ThinkPad E585

To solve all these issues mentioned here easier just install the latest BIOS update from Lenovo support website. Missing IVRS map in ACPI Table, add `amd_iommu=pt ivrs_ioapic[32]=00:14.0` in [kernel parameters](../../Kernel_parameters.md). In order to get X to work correctly, add `iommu=soft` in [kernel parameters](../../Kernel_parameters.md) (Linux 4.20 only). In order to get microsd (SDHCI) working, `echo 'options sdhci debug_quirks2="0x8000"' > /etc/modprobe.d/sdhci.conf` and change module load order `MODULES=(sdhci sdhci_pci)` in `/etc/mkinitcpio.conf` (line 7). Do not forget to run `mkinitcpio -p linux` afterwards. Bluetooth does not work until a suspend/resume cycle occurs.

## ThinkPad E595

Update the BIOS, if missing IVRS map in ACPI Table.

BIOS update can help if Ethernet is not working.

MicroSD does not work out of the box, see [#ThinkPad E585](troubleshooting.md#thinkpad-e585) to fix it.

## ThinkPad E15 Gen 2

Resume from hibernate will not work until `intel_lpss_pci` is added to `MODULES()` in `/etc/mkinitcpio.conf`. See [Power management/Suspend and hibernate#Suspend/hibernate does not work, or does not work consistently](../../Power_management/Suspend_and_hibernate.md) for details.

After recovery from suspend, shortly thereafter, system reboots without user interaction. A [workaround](https://forums.lenovo.com/t5/Ubuntu/E15-gen-2-reboots-1-min-after-recovery-from-suspend/m-p/5081203) is available if you are willing to sacrifice suspend-to-ram for suspend-to-idle. The BIOS has two "Sleep State" options, called "Windows" (suspend-to-idle) and "Linux" (suspend-to-ram), which you can find in at Config -> Power -> Sleep State. If you change the setting to "Windows", this will change the state from suspend-to-ram to suspend-to-idle. You can see this if you run `cat /sys/power/mem_sleep` before and after the change.

The trackpoint and physical buttons will stop working after resuming from hibernate. Use `modprobe -r psmouse` followed by `modprobe psmouse` to get the functionailty back

Fingerprint reader is unsupported. Neither `fprintd` nor `libfprintd-tod` will work.

If the Fn keys do not work, to update the BIOS, download the "Bootable CD" of the [BIOS Update](https://pcsupport.lenovo.com/us/en/products/laptops-and-netbooks/thinkpad-edge-laptops/thinkpad-e15-gen-2-type-20t8-20t9/downloads/driver-list/component?name=BIOS%2FUEFI), and use [geteltorito](https://aur.archlinux.org/packages/geteltorito/) (AUR) to extract the .img from the .iso with `geteltorito.pl -o bios.img downloaded.iso`, then use [etcher](../../USB_flash_installation_medium.md) / [mintstick](https://aur.archlinux.org/packages/mintstick/) (AUR) / [dd](../../Dd.md) to make a bootable USB. See [\[7\]](https://makandracards.com/operations/39925-lenovo-laptop-bios-update-with-linux) for details.

## Thinkpad E16 Gen 1 (AMD)

- Fingerprint sensor: Requires the proprietary libfprint-2-tod1-goodix [libfprint-2-tod1-goodix](https://aur.archlinux.org/packages/libfprint-2-tod1-goodix/) (AUR) driver.

## ThinkPad T440p

- ClickPad: the whole trackpad clicks, and disabling the trackpad using older versions of synclient makes the trackpoint essentially unusable. This has been resolved in newer versions of [xf86-input-synaptics](https://archlinux.org/packages/?name=xf86-input-synaptics).
  - See [\[8\]](https://who-t.blogspot.com.au/2014/03/xorg-synaptics-support-for-lenovo-t440.html) and its previous version, [\[9\]](https://who-t.blogspot.com.au/2013/12/lenovo-t440-touchpad-button.html).
  - Install [xf86-input-mtrack](https://aur.archlinux.org/packages/xf86-input-mtrack/) (AUR) for alternative drivers.
- Audio:
  - HDMI audio is the default audio output device. Consult the [ALSA](../../Advanced_Linux_Sound_Architecture.md) page for details on changing the default.
  - As the X100e/Mini10, it is possible to mute the headset and speaker outputs separately to the master. Muting the speaker output improves bass output on the headset port.
  - If the system fails to wake from sleep, it can lose sync with the internal audio card and speakers/headphones may fail to work. In this case, put the system to sleep, and wake it again and audio functionality should be restored.
- The fingerprint sensor is a Validity VFS5011, available in [fprint](../../Fprint.md).
- thinkpad_acpi:
  - To toggle Fn-Lock, press Fn + Esc, this will toggle the LED on the keyboard. While the Fn LED is on all Fn functionalities work as intended out of the box.
  - Controlling the 'glowing I' LED is apparently not possible.
  - fan control does not seem to work.
- Graphics and Video:
  - With the integrated GPU, [xrandr](../../Xrandr.md) can crash while attaching or detaching displays connected via the dock.
  - The built-in miniDisplayPort will sometimes spew I²C issues into the kernel log.
  - [Hardware video acceleration](../../Hardware_video_acceleration.md) is highly recommended as it performs significantly better than CPU decoding of large media files.
  - **The BIOS should not be upgraded past version 1.14, as newer BIOSes cause memory corruption when used with Bumblebee.** See [Bumblebee GitHub](https://github.com/Bumblebee-Project/bbswitch/issues/78#issuecomment-42741698)
- Connectivity:
  - Bluetooth is *extremely* fragile. The controller works fine most of the time, but can cause the system to wedge totally on sleep/wake cycles, especially if a connection was active at sleep. Disable the controller using `bluetoothctl` before sleeping.

## ThinkPad X260

[Panel Self-Refresh](https://en.wikipedia.org/wiki/DisplayPort#eDP) (PSR) can cause the screen to randomly freeze every few minutes. This can be fixed by [disabling PSR](../../Intel_graphics.md#screen-flickering).

See <https://reddit.com/r/archlinux/comments/gu0a8a/> for more details.

## ThinkPad P14/P15/T14/T15 Gen 2 CPU throttling

On some models an issue has been observed, where they operate at a TDP much lower compared to Windows, even when using the performance CPU governor. The result is severe CPU throttling - see issue [\[10\]](https://github.com/erpalma/throttled/issues/265). The solution is to install `throttled` and start/enable the `throttled.service` systemd service.

## IdeaPad Y700

The subwoofer needs <https://gist.github.com/BXZ/48cd8173807676a1402cf4bc7928c0c0> to get it working.

## IdeaPad 3 14IIL05

*Touchpad fixed in recent kernels(or is it systemd, i have lost overview)(1-2 months ago or so i think and the date now is: 19.03.2023) so disregard the below if you have updated your system recently*

Passing pci=nocrs as kernel parameter fixes the touchpad. Unfortunately this also disabled my Wi-Fi (it was seen by iwctl but never presented a station no matter what i did). I see others online also have this problem(various posts on stackexchange etc). I finally managed to fix it by *also* passing pci=realloc so the full line is:

```
pci=nocrs pci=realloc
```

for getting both Wi-Fi and touchpad working.

Note: I am using refind as boot manager(holy cow so much more straight-forward and less confusing than grub2) and i seem to recall being unable to boot with pci=realloc using grub2. This could just be me dreaming though so it probably bears testing first.

Everything else works, except the brightness keys -- which sometimes work, and sometimes do not. I have not figured out in which instance they work or not yet. I managed a fix which was to bind ctrl+f11 and ctrl+f12 in KDE to be able to set the brightness(up/down) all the time.

## B50-70

- UEFI:
  - to be able to disable Secure Boot (necessary for dual boot, not needed for Linux only), you have to switch from "UEFI first" to "UEFI only" (or something like this) in UEFI setup menu; the Secure Boot option appears then on the Security tab
  - after UEFI update having Linux and Windows installed, the Linux [boot loader](../../Arch_boot_process.md#boot-loader) ceased to be the default one, UEFI started to load Windows by default and it was impossible to select the Linux one in the UEFI boot menu and in the UEFI setup - reinstalling the boot loader helped; having no access to a boot media that supports UEFI, a solution might be also replacing the Windows EFI boot loader file with a Linux one temporarily, in order to be able to boot Linux from HDD
  - for the UEFI update, a Windows OS is needed
- Touchpad:
  - Synaptics - works after installing Synaptics drivers from repo, possible to change behaviour (like reaction for double tap) according to your wish
- Video:
  - in laptops with dual video card (Intel and ATI) - detects both, Intel is active as a default, not checked if it is possible at all to switch between them

### Operation with a HDD caddy

When you install an SSD in the place of the HDD and you want to have your HDD still inside the laptop, it is possible to install it in the place of the optical drive in a special "HDD caddy". The optical drive is of 9 mm height, but a 9,5 mm caddy (ultra slim) fits in the slot. A caddy with a SATA interface is needed. It is difficult to separate the front bezel from the original optical drive (and opening its case does not help, but brings a danger of making a mess in the opening mechanism; the only option is just to pull the bezel using a bit of force, but you risk breaking the latches).

While the HDD installed instead of the optical drive operates flawlessly in Windows, it was not going to work out of the box in Linux, at least in one case. The kernel tries to establish a connection with the disk, but fails to do it (`SATA link down` entry in `/var/log/messages`). The solution is to force a 1.5 Gbps transfer speed (instead of 6 Gbps) by adding a `libata.force=` kernel parameter. See [\[11\]](https://docs.kernel.org/admin-guide/kernel-parameters.html) for details.

## N200 (3000)

Sound: You may have to append `options snd_hda_intel model=lenovo` to `/etc/modprobe.d/modprobe.conf` for sound to work.

## S21e-20

Tested with [broadcom-wl-dkms](https://archlinux.org/packages/?name=broadcom-wl-dkms) 802.11 wireless driver

There is an issue with tpacpi-bat not reporting the right value for the stop threshold. This seems to be related to a buggy BIOS and can not be fixed application wise.

See <https://github.com/teleshoes/tpacpi-bat/issues/44>

## IdeaPad "Pink Sardine" internal microphone not working

The driver for the internal microphone for the IdeaPad laptops using the "Pink Sardine" platform is not loaded by default. First of all, identify the PCI audio device:

`# lspci -knnd ::0480`
```
35:00.5 Multimedia controller [0480]: Advanced Micro Devices, Inc. [AMD] ACP/ACP3X/ACP6x Audio Coprocessor [1022:15e2] (rev 63)
	Subsystem: Lenovo ACP/ACP3X/ACP6x Audio Coprocessor [17aa:3888]
	Kernel driver in use: snd_pci_ps
```

To ensure the kernel module `snd_pci_ps` is properly loaded, [create](../../Help/Reading.md#append-add-create-edit):

`/etc/modules-load.d/sound.conf`
```
snd-pci-ps
snd-soc-ps-mach
```

Then reboot to confirm the microphone is now working.

### Windows updates

It has been observed with consistency that Windows updates are what triggers the laptop's BIOS to enter an inconsistent state that makes it impossible to enter suspend.

An obvious tell is if the power button starts flashing
