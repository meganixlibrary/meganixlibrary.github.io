---
title: "Xc3sprog"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Xc3sprog"
license: "GFDL-1.3-or-later"
categories: ["Development"]
revision: 881545
updated: "2026-07-15"
---

# Xc3sprog

[xc3sprog](https://xc3sprog.sourceforge.net/) is a suite of utilities for programming Xilinx FPGAs, CPLDs, and EEPROMs with the Xilinx Parallel Cable and other JTAG adapters

## Installation

[Install](Help/Reading.md#installation-of-packages) the [xc3sprog-svn](https://aur.archlinux.org/packages/xc3sprog-svn/) (AUR) package.

## Devices

### Xilinx USB JTAG

Initially has `USBID=03fd:000f`, after proper initialization becomes `03fd:0008`.

- [install](Help/Reading.md#installation-of-packages) [fxload](https://aur.archlinux.org/packages/fxload/) (AUR)
- extract `xusb_xlp.hex` from [Xilinx ISE](Xilinx_ISE_WebPACK.md)
- [create](Help/Reading.md#append-add-create-edit):

`/etc/udev/rules.d/99-xilinx.rules`
```
SUBSYSTEM=="usb", ACTION=="add", ATTR{idVendor}=="03fd", ATTR{idProduct}=="000f", RUN+="/usr/bin/fxload -v -t fx2 -I /path/to/xusb_xlp.hex -D $tempnode"
```

- [reload udev rules](Udev.md#loading-new-rules) and replug JTAG
- test connection with `xc3sprog -c xpc -j`
