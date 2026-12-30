---
title: "Display control"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Display_control"
license: "GFDL-1.3-or-later"
categories: ["Display control", "Laptops"]
revision: 883709
updated: "2026-08-21"
---

# Display control

Display control protocols facilitate software defined manipulation of monitor parameters via auxiliary signalling channels, specifically DDC/CI over I²C or DisplayPort AUX. These permit programmatic adjustment of luminance, contrast, input switching, and power states. Feature parity and functional availability are strictly governed by the hardware's adherence to the [MCCS](https://www.ddcutil.com/mccs%20background/) specification and can vary widely.

In modern Linux environments, display device access is mediated dynamically via `udev` and `logind` device ACLs. This architecture supersedes the requirement for manual assignment to the legacy `video` group, ensuring granular, session-based permission management.

## Hardware-only

These limited implementations can mostly be found in older laptops. Hardware-only meaning there is no software interface for backlight control so the user can only use preset keyboard keys/combinations or a dedicated rotating-type/sliding-type switch or a knob. Old CRT computer monitors also had hardware brightness control.

## Vendor-specific

Vendor-specific implementations and also some related tools are well presented in [Backlight](Backlight.md). Vendor-specific [ACPI](ACPI_modules.md) implementations and [GPU hacks](Backlight.md#setpci) without a standard [kernel](Kernel.md) interface also fall in this limited category, as do external displays with a custom protocol over UART/USB and similar. These are typically not supported in [desktop environments](Desktop_environment.md).

## ACPI

[ACPI-module implementations](ACPI_modules.md) are only found in laptops and PCs with integrated displays (such as AIOs), but partially standardized and accessible from software. ACPI implementations with `/sys/class/backlight` interface are usually well-supported in [desktop environments](Desktop_environment.md), but no other display control features are available.

## DPMS

While omnipresent in computer hardware and well-supported in software for a long time, the [Display Power Management Signaling](Display_Power_Management_Signaling.md) only allows for display power management into 2-4 states, but no finer [backlight](Backlight.md) or other control. In TV setups it can switch the panel state at best, but it cannot wake or suspend a TV.

## (E-)DDC/CI

The [(Enhanced) Display Data Channel / Command Interface](Backlight.md#external-monitors) interface carries *M*onitor *C*ontrol *C*ommand *S*et (MCCS) over [I2C](I2C.md) and can complement or even replace DPMS in computer hardware. Even though DDC 1.0 was published in 1994 and E-DDC 1.0 in 1999, the feature has only started to appear in standalone computer monitors in 2010s. Besides power and [backlight](Backlight.md#external-monitors) management it has an extensive command set for controlling all display settings supported in its controller. [ddcutil](https://archlinux.org/packages/?name=ddcutil) (GUI: [ddcui](https://archlinux.org/packages/?name=ddcui)) and [ddccontrol](https://aur.archlinux.org/packages/ddccontrol/) (AUR) (GUI: [gddccontrol](https://aur.archlinux.org/packages/gddccontrol/) (AUR)) are the tools to look at. For backlight control it is possible to create `/sys/class/backlight` interface with [ddcci-driver-linux-dkms](https://aur.archlinux.org/packages/ddcci-driver-linux-dkms/) (AUR), which enables desktop integration, but still needs mainlining.

## eDP v1.2

Embedded Display Port (eDP) introduced a display control protocol in version 1.2 working through the auxiliary DisplayPort channel, superseding DDC/CI in embedded/laptop displays.[\[1\]](https://www.vesa.org/wp-content/uploads/2010/12/DisplayPort-DevCon-Presentation-eDP-Dec-2010-v3.pdf)

## HDMI-CEC

[HDMI - Consumer Electronics Control](HDMI-CEC.md) is an additional I2C-like, but very slow bus for waking and controlling standalone enduser devices such as TVs. Available from HDMI 1.0, it uses pin 13 in a HDMI connector and it needs a tiny bit of additional hardware to drive the bus. Somehow it is typically not supported in PC GPUs so additional hardware is needed. Specialised [USB-CEC adapters](HDMI-CEC.md#cec-adapter) are not cheap and abundant, a better alternative is to use [kernel](Kernel.md) driver which uses auxiliary channel of [DisplayPort for HDMI-CEC](HDMI-CEC.md#tunneling-over-displayport) signalling, but it works only with [a select few](https://docs.kernel.org/admin-guide/media/cec.html#displayport-to-hdmi-adapters-with-working-cec) DP-to-HDMI adapters. On the other hand [native HDMI-CEC](HDMI-CEC.md#native-cec) support is [normal](https://docs.kernel.org/admin-guide/media/cec.html#supported-hardware-in-mainline) in ARM single-board computers and certain Android devices. Desktop HDMI-CEC integration in Arch Linux is currently [manual](HDMI-CEC.md#software-setup), but manageable for simple setups such as waking TV from standby. Supported in userspace primarily through `cec-ctl` from [v4l-utils](https://archlinux.org/packages/?name=v4l-utils) or alternatively with `cec-client` from [libcec](https://archlinux.org/packages/?name=libcec).
