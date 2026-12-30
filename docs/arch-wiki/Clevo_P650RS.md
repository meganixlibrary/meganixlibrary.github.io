---
title: "Clevo P650RS"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Clevo_P650RS"
license: "GFDL-1.3-or-later"
categories: ["Clevo"]
revision: 888789
updated: "2026-10-26"
---

# Clevo P650RS

The P650RS is a device by the Taiwanese OEM manufacturer Clevo. It is also sold as Sager NP8153-S and many other names. The hardware is configurable and includes an Intel Skylake Core i7, NVIDIA 1070M graphics, USB-C connectors, a fingerprint reader, mini DisplayPort as well as HDMI connections, and more.

## Graphics

The Clevo is available in switchable, and non-switchable configurations. In configurations with both integrated and discrete GPUs, the BIOS includes an an option (`MSHYBRID`) to disable the integrated card, rendering it the same as the dedicated GPU model.

### Discrete only

Given this laptop has a mux, it does not require PRIME configuration to make use of the dedicated graphics card in full even though it should be possible. Installation should follow [NVIDIA](NVIDIA.md) after setting and booting with `DISCRETE` BIOS option.

Using the NVIDIA proprietary driver (testing with 375.20) the backlight may not come back on after the display has gone to sleep. A workaround is to drop to console (e.g. Ctrl-Alt-F2) and then back to X.

### Switchable / Optimus

Xorg may not work out of the box with a `no screens found` error.

Xorg selects the dGPU when in fact it is the integrated one that has the control of the screen. This is probably an issue only fixable with a BIOS update (testing against v1.05.03, it will not work).

To overcome this a xorg configuration file needs to be created telling xorg the correct address and driver combination. This can be done by creating (or adding the line with `BusID` in:

`/etc/X11/xorg.conf.d/20-intel.conf`
```
Section "Device"
        Identifier "Intel Graphics"
        Driver     "intel"
        BusID      "PCI:x:x:x"    # <<<< replace with correct address
EndSection
```

Details and further advice can be found in pages [Intel graphics](Intel_graphics.md) and [Xorg](Xorg.md).

This will yield a working setup, but the dGPU will not be useable at all and will still be on and consuming quite a lot of energy.

To enable the use of the dedicated graphics card see [Bumblebee](Bumblebee.md).

> **Note:** Automatic turn off of dGPU through [bbswitch](https://aur.archlinux.org/packages/bbswitch/) (AUR) will not work with current version. There are two known related issues, see [Bumblebee#Broken power management with kernel 4.8](Bumblebee.md#broken-power-management-with-kernel-48) and [Bumblebee#Lockup issue (lspci hangs)](Bumblebee.md#lockup-issue-lspci-hangs) for details. As a workaround, try adding boot parameters `pcie_port_pm=off acpi_osi=! acpi_osi="Windows 2009"`.

All DisplayPort and HDMI ports seem to be connected to the dGPU which involves extra steps to get them working.

## Power management

Using switchable graphics and standard [TLP](TLP.md) configuration, this laptop should manage ~10-14W of static load. YMMV of course.

The dGPU cannot be turned off automatically as a function of being in use at this moment though (see [#Switchable / Optimus](Clevo_P650RS.md#switchable--optimus)). If left on, the system will take >20W on idle though.

## Keyboard backlight

> **This article or section is out of date.** **Reason:** The AUR package suggested [no longer built](https://lists.archlinux.org/archives/list/aur-requests@lists.archlinux.org/thread/BP4Y47KYTPISEMWRCTXQZ6QJU34NBCFZ/#TOAHDYGGTYWLEGM62LYBBP733S6J5O5Y) and was removed, is [clevo-drivers-dkms-git](https://aur.archlinux.org/packages/clevo-drivers-dkms-git/) (AUR) a maintained equivalent? (Discuss in [Talk:Clevo P650RS](https://wiki.archlinux.org/title/Talk:Clevo_P650RS))

For the white keyboard backlight, no special actions are required. However the RGB-backlit keyboard will not work out of the box.

To enable the Keyboard, the installation of the [clevo-xsm-wmi](https://aur.archlinux.org/packages/clevo-xsm-wmi/) (AUR) \[[broken link](https://wiki.archlinux.org/title/Help:Procedures#Fix_broken_package_links): package not found\] package is required.

The colors of the three sections can be controlled, after loading the kernel module, the special keys on the keyboard (`Fn++`, `Fn+-`, `Fn+*`, `Fn+/`) should work.

## Wi-Fi

> **This article or section is out of date.** **Reason:** The AUR package suggested [no longer built](https://lists.archlinux.org/archives/list/aur-requests@lists.archlinux.org/thread/BP4Y47KYTPISEMWRCTXQZ6QJU34NBCFZ/#TOAHDYGGTYWLEGM62LYBBP733S6J5O5Y) and was removed, is [clevo-drivers-dkms-git](https://aur.archlinux.org/packages/clevo-drivers-dkms-git/) (AUR) a maintained equivalent? (Discuss in [Talk:Clevo P650RS](https://wiki.archlinux.org/title/Talk:Clevo_P650RS))

Wi-Fi seems to work well and coexist nicely with Bluetooth. Consider enabling antenna aggregation to take the most out of the hardware: [iwlwifi](Network_configuration/Wireless/troubleshooting-drivers-and-firmware.md#iwlwifi).

When using the [clevo-xsm-wmi](https://aur.archlinux.org/packages/clevo-xsm-wmi/) (AUR) \[[broken link](https://wiki.archlinux.org/title/Help:Procedures#Fix_broken_package_links): package not found\] package, the `Fn+F11` combination to toggle air plane mode also works.

## Webcam

As with the [Clevo W840SU](Clevo_W840SU.md) the webcam must be activated with `Fn-F10` before it will show up in the device list. This survives a reboot.
