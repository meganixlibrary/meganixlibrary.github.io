---
title: "Alienware M15 R6"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Alienware_M15_R6"
license: "GFDL-1.3-or-later"
categories: ["Alienware"]
revision: 830892
updated: "2025-04-05"
---

# Alienware M15 R6

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| Wi-Fi |  | Yes |
| Bluetooth |  | Yes |
| [Touchpad](Alienware_M15_R6.md#input) |  | Yes |
| [Audio](Alienware_M15_R6.md#audio) |  | Yes |
| [GPU (Intel)](Alienware_M15_R6.md#video) |  | Yes |
| [GPU (NVIDIA)](Alienware_M15_R6.md#video) |  | Yes |
| Webcam |  | Yes |

While Arch Linux works out of the box on this laptop, this page contains recommendations for running it on the Alienware M16 R6 (2021). With some configuration almost all the hardware is well supported. Exceptions are the lighting, S3 state of suspend and anything above 60Hz on supported built-in panels.

## Firmware

The BIOS settings can be accessed by repeatedly pressing the F2 at boot. In here, the SATA Mode is, by default, at "AHCI" and hence needless to modify. If at all you have tinkered with this option, reverting back to "AHCI" is a must for installing Arch.

- If dual booting with an existing Windows installation, Windows may not boot after the change but [this can be fixed without a reinstallation](https://triplescomputers.com/blog/uncategorized/solution-switch-windows-10-from-raidide-to-ahci-operation/) before changing the mode
- Change Fastboot to "Thorough" as it prevents intermittent boot failures
- Disable secure boot to allow Linux to boot

Installation of Arch Linux can proceed normally. Refer to the [installation guide](https://wiki.archlinux.org/title/Installation_guide) for more information. `iwctl` detects the NIC without any workaround; Wi-Fi and LAN work out of the box.

## Suspend and Hibernate

### Suspend

The popular S3 state of suspend is not supported as, unfortunately, [Dell has excluded it at a BIOS level](https://www.dell.com/community/XPS/XPS-13-9310-Ubuntu-deep-sleep-missing/td-p/7734008) on the newer notebooks.

See [Power management/Suspend and hibernate#Changing suspend method](Power_management/Suspend_and_hibernate.md#changing-suspend-method).

### Hibernate

Hibernation is the best alternative to combat the absence of S3 state of suspend and can be achieved by simply [setting up and configuring a swap file](Power_management/Suspend_and_hibernate.md#hibernation). The major advantage here is the 0% power drain over time.

## Input

While the trackpad works perfectly out of the box with the [libinput](Libinput.md) driver, the keyboard has a few quirks.

### Keyboard

- Windows key lock (Fn+Super) and function lock (Fn+Esc) work perfectly
- F1 for performance mode works perfectly; fans max out
- F12 for disabling the trackpad is nonfunctional but it can be [assigned a shortcut](Keyboard_shortcuts.md)
- Hardware mic mute is nonfunctional as the kernel does not, as yet (`5.15.4-arch1-1`), recognize its [scancode](Keyboard_input.md) but then again can be remapped to another key

## Audio

The audio card requires [Sound Open Firmware](Advanced_Linux_Sound_Architecture.md#firmware).

## Video

Though the Intel and Nvidia GPUs [Optimus#Available methods can work independently](NVIDIA.md), they are fully functional through [Optimus](https://github.com/Askannz/optimus-manager) despite the BIOS indicating no support for hybrid mode.

### DisplayPort and HDMI

The DisplayPort, accessible via the type-C port at the back, is wired directly to the Intel GPU and hence can output video even with a completely disabled Nvidia GPU. This is the default configuration and works out of the box.

The HDMI port is wired directly to the Nvidia GPU and hence requires an [NVIDIA](NVIDIA.md) driver. Nonetheless, the power drain will be prodigious and disabling the Nvidia card altogether is also not an option, in which case there will be no video out through HDMI.

There is no way to get output from the Nvidia GPU through the type-C port and from the Intel GPU through the HDMI port even with Optimus configured perfectly.

## Lighting

Presently, there is no third party support for the lights although there is a [good issue to track](https://github.com/rsm-gh/akbl/issues/101) on the akbl repository.
