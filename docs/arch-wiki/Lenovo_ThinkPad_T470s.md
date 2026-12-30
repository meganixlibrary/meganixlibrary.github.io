---
title: "Lenovo ThinkPad T470s"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Lenovo_ThinkPad_T470s"
license: "GFDL-1.3-or-later"
categories: ["Lenovo"]
revision: 833889
updated: "2025-05-14"
---

# Lenovo ThinkPad T470s

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| GPU |  | Yes |
| Wireless |  | Yes |
| Mobile broadband | `1199:9079` | Yes |
| Audio |  | Yes |
| TrackPoint |  | Yes |
| Touchpad |  | Yes |
| Smartcard reader | `058f:9540` | Yes |
| Bluetooth | `0bda:0316` | Yes |
| Fingerprint reader | `138a:0097` | Yes |

This article covers the installation and configuration of Arch Linux on a Lenovo Thinkpad T470s.

For a general overview of laptop-related articles and recommendations, see [Laptop](Laptop.md).

## Firmware

As of writing, the current BIOS version is 1.54. By visiting the downloads section (for the type HG/HF T470s) an ISO can be downloaded and burned to disk which will perform the update [\[1\]](https://pcsupport.lenovo.com/us/en/products/laptops-and-netbooks/thinkpad-t-series-laptops/thinkpad-t470s/downloads)

This laptop is unique in that it retains the Thinkpad dock connection as well as provides docking ability over USB-C. We have tested with the [Thinkpad Ultra Dock](https://www.thinkwiki.org/wiki/ThinkPad_Ultra_Dock) and are able to utilize multiple HiDPI monitors via individual connections (e.g. no display port chaining). There are published [firmware updates](https://support.lenovo.com/us/en/solutions/pd014572) for the dock that require Windows to install. DisplayPort chaining works via USB-C to DisplayPort adapter.

### Updating the BIOS

#### Via a USB key

In order to update the BIOS/UEFI using a USB key, download the "BIOS Update (Bootable CD)" ISO from [\[2\]](https://pcsupport.lenovo.com/at/en/products/LAPTOPS-AND-NETBOOKS/THINKPAD-T-SERIES-LAPTOPS/THINKPAD-T470S/downloads/DS120418) and follow the instructions on [Flashing BIOS from Linux#Bootable optical disk emulation](Flashing_BIOS_from_Linux.md#bootable-optical-disk-emulation).

#### Using fwupd

1. [Install](Help/Reading.md#installation-of-packages) [fwupd](https://archlinux.org/packages/?name=fwupd)
2. Get the official update utility from [\[3\]](https://pcsupport.lenovo.com/us/en/products/laptops-and-netbooks/thinkpad-t-series-laptops/thinkpad-t470s/downloads/ds120418-bios-update-utility-bootable-cd-for-windows-10-64-bit-81-64-bit-7-32-bit-64-bit-linux-thinkpad-t470s) and follow the instructions from the same page.

## Kernel and hardware support

[Hardware video acceleration](Hardware_video_acceleration.md) with Kaby Lake seems to work fine via [VA-API](Hardware_video_acceleration.md).

## Mobile broadband

The mobile broadband card is a [Sierra EM7455](https://www.sierrawireless.com/products-and-solutions/embedded-solutions/networking-modules/). It works with [Google's Project Fi](https://fi.google.com).

## Configuration

### Fingerprint reader

As of December 2024, the fingerprint reader is still under [prototype development](https://github.com/uunicorn/python-validity), but works just fine.

While [fprintd](https://archlinux.org/packages/?name=fprintd) does not yet support the sensor, it can be set up using [python-validity](https://aur.archlinux.org/packages/python-validity/) (AUR) and [open-fprintd](https://aur.archlinux.org/packages/open-fprintd/) (AUR) - install the packages and configure the sensor as described in [fprint#Configuration](Fprint.md#configuration).

Do note that some packages have a hard dependency on [fprintd](https://archlinux.org/packages/?name=fprintd) (e.g. [pam-fprint-grosshack](https://aur.archlinux.org/packages/pam-fprint-grosshack/) (AUR)) - for those you will have to edit the [PKGBUILDs](https://wiki.archlinux.org/title/PKGBUILD) to remove the dependency and build the packages manually.

## Troubleshooting

### Fan does not spin down after suspend-resume

On [gnome-shell](https://archlinux.org/packages/?name=gnome-shell) via [wayland](Wayland.md), suspend-resume results in the fan holding at 100% without ever spinning down. Alternatively if you use [xorg](Xorg.md) this does not seem to happen. This issue has been resolved in BIOS/UEFI version 1.20.

### HDMI audio does not work with PulseAudio

The [Intel HD](Advanced_Linux_Sound_Architecture/Troubleshooting.md#hd-audio) audio module manages both the internal analog audio devices (e.g. speakers, mic, headphone jack) and the HDMI / DisplayPort audio outputs. Which inputs / outputs are used is selectable via the card profile. The profile selection can be changed using the [pavucontrol](https://archlinux.org/packages/?name=pavucontrol) application in the *Configuration* tab.

*Analog Stereo Duplex* is the default, using the internal speakers / headphone jack and the internal microphone. To feed audio out the internal HDMI port while still using the internal microphone for input, select *Digital Stereo (HDMI 2) Output + Analog Stereo Input*.

[PulseAudio](PulseAudio.md) will remember this selection and auto switch to/from it based on the status of the HDMI port.

## See also

- [ThinkWiki page](https://www.thinkwiki.org/wiki/Category:T470s)
- [Product Specifications Reference (PSREF)](https://psref.lenovo.com/syspool/Sys/PDF/ThinkPad/ThinkPad_T470s/ThinkPad_T470s_Spec.PDF)
- [Lenovo Support Page](https://support.lenovo.com/us/en/products/Laptops-and-netbooks/ThinkPad-T-Series-laptops/ThinkPad-T470s?beta=false)
