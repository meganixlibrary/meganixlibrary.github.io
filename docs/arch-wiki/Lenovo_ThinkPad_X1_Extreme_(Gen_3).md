---
title: "Lenovo ThinkPad X1 Extreme (Gen 3)"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Lenovo_ThinkPad_X1_Extreme_(Gen_3)"
license: "GFDL-1.3-or-later"
categories: ["Lenovo"]
revision: 831710
updated: "2025-04-12"
---

# Lenovo ThinkPad X1 Extreme (Gen 3)

The [Thinkpad X1E Gen 3](https://www.lenovo.com/us/en/laptops/thinkpad/thinkpad-x1/ThinkPad-X1-Extreme-Gen-3/p/22TP2X1X1E3) is workstation/multimedia laptop from Lenovo's 2020 ThinkPad X lineup.

See [Laptop](Laptop.md) for generic laptop-related information, or [ThinkPad](Laptop/Lenovo.md) for other ThinkPad laptops.

## Secure Boot

[Secure Boot](Unified_Extensible_Firmware_Interface/Secure_Boot.md) with custom keys is fully and officially supported.

[Install](Help/Reading.md#installation-of-packages) the [sbctl](https://archlinux.org/packages/?name=sbctl) package. In UEFI, enable Secure Boot and set *Platform Mode* to *Setup Mode*. Then, follow <https://github.com/Foxboron/sbctl#key-creation-and-enrollment> and <https://github.com/Foxboron/sbctl#signatures>.

> **Tip:** See the tip in [Unified Extensible Firmware Interface/Secure Boot#Using sbkeysync](Unified_Extensible_Firmware_Interface/Secure_Boot/implementing-secure-boot.md#using-sbkeysync) if write errors are encountered. Follow the [chattr(1)](https://man.archlinux.org/man/chattr.1) suggestion in the tip before enrolling your keys.

## Audio

### Built-in audio

This laptop requires [Sound Open Firmware](Advanced_Linux_Sound_Architecture.md#firmware) in order for the soundcard to work.

[Blacklist](Kernel_module.md#blacklisting) the `snd_hda_intel` and `snd_soc_skl` modules.

Configure PulseAudio's to load [ALSA](Advanced_Linux_Sound_Architecture.md) modules with the correct `device` and `channnel` settings, by adding these two lines to `/etc/pulse/default.pa`:

```
load-module module-alsa-sink device=hw:0,0 channels=4
load-module module-alsa-source device=hw:0,6 channels=4
```

Unmute the Master channel:

```
$ alsamixer -c 0
```

Then press `m` on your keyboard.

## Video

The X1 Extreme comes with two graphics cards: the Intel CometLake UHD and Nvidia GeForce GTX 1650 Ti. The display is connected to the Intel card and the HDMI port is physically connected to the GeForce.

### Xorg.conf with PRIME

Using the proprietary driver from [NVIDIA](NVIDIA.md), you can set the laptop to run on Intel and only use NVIDIA if triggered manually by running *prime-run*. To do so, the [xorg.conf](Xorg.md#configuration) needs to explicitly define NVIDIA as a non–primary GPU:

```
Option "PrimaryGPU" "no"
```

No configuration for Intel is needed unless tweaking is required.

Follow [PRIME](PRIME.md) for full featured setup.

## Integrated webcam

The integrated webcam needs the [uvcvideo](https://www.linuxtv.org/wiki/index.php/Uvcvideo) kernel module to be loaded to work. See [Kernel module](Kernel_module.md) for module-loading instructions.

## Trackpoint and trackpad

It may be necessary to add the following to configure the psmouse module to get the trackpoint and trackpad to respond at all.

```
# rmmod psmouse
# modprobe psmouse proto=exps
```

To permanently make the change

`/etc/modprobe.d/psmouse.conf`
```
options psmouse proto=exps
```
