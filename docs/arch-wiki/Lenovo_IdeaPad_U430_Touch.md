---
title: "Lenovo IdeaPad U430 Touch"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Lenovo_IdeaPad_U430_Touch"
license: "GFDL-1.3-or-later"
categories: ["Lenovo"]
revision: 885910
updated: "2026-09-19"
---

# Lenovo IdeaPad U430 Touch

## Installation

To install Arch, turn your device completely off (shutdown Windows). Now press the little switch on the left side of the device near the Ethernet port. You are now able to enter the BIOS and disable [Secure Boot](Unified_Extensible_Firmware_Interface/Secure_Boot.md). After that, save your settings and shutdown the machine once more. After pressing the small button again, you may enter the boot menu and choose your USB installation medium.

You are probably greeted now by complete darkness, press `F12` a few times to brighten up your screen.

## Graphics

Graphics work well out of the box after installing [xf86-video-intel](https://archlinux.org/packages/?name=xf86-video-intel). [Bumblebee](Bumblebee.md) works very well too, if you want to use the integrated [NVIDIA](NVIDIA.md) card. Be sure to also install [bbswitch](https://aur.archlinux.org/packages/bbswitch/) (AUR) and [primus](https://archlinux.org/packages/?name=primus).

If you do not want to use [Optimus](NVIDIA_Optimus.md), consider disabling it in the BIOS, there is an option for this.

## Track-pad

Copy and edit `/etc/X11/xorg.conf.d/50-synaptics.conf` until it fits your needs. Here is an example:

`/etc/X11/xorg.conf.d/55-synaptics-u430t.conf`
```
# prevent the settings app from overwriting our settings:
# gsettings set org.gnome.settings-daemon.plugins.mouse active false
 
 
Section "InputClass"
    Identifier "nathan touchpad catchall"
    MatchIsTouchpad "on"
    MatchDevicePath "/dev/input/event*"
    Driver "synaptics"
 
    Option "TapButton1" "1"
    Option "TapButton2" "3"
    Option "TapButton3" "2"

    # accurate tap-to-click!
    Option "FingerLow" "50"
    Option "FingerHigh" "55"
 
    # prevents too many intentional clicks
    Option "PalmDetect" "0"
 
    # vertical and horizontal scrolling, use negative delta values for "natural" scrolling
    Option "VertTwoFingerScroll" "1"
    Option "VertScrollDelta" "75"
    Option "HorizTwoFingerScroll" "1"
    Option "HorizScrollDelta" "75"
 
    Option "MinSpeed" "1"
    Option "MaxSpeed" "1"
 
    Option "AccelerationProfile" "2"
    Option "ConstantDeceleration" "4"

    # Disable Soft buttons
    Option "SoftButtonAreas" "0 0 0 0 0 0 0 0"
EndSection
```

## Hot-keys

Work perfectly. There is a setting in the BIOS to switch the function keys, so that they (`F1-F12`) work as intended.

## Power management

There is a noticeable drop in battery run-time compared to Windows 8, but there are tools to improve from about 3h to almost 6h.

First, if you are using it, make sure [Bumblebee](Bumblebee.md) and most important bbswitch are properly set up. If not, it may happen that your NVIDIA card runs at all times! If that's the case your device will get a lot hotter and louder than in normal operation.

Check if your card is on or off with `cat /proc/acpi/bbswitch`

For general power management and if you do not want to tweak every setting yourself, install and enable [TLP](TLP.md).

DO NOT install laptop-mode, cpupower, or any other power-management tools in addition to tlp. cpupower may even break p-state (powersaving) of your Haswell CPU, modern CPUs know how to handle themselves.
