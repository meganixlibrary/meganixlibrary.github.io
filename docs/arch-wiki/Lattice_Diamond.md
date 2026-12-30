---
title: "Lattice Diamond"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Lattice_Diamond"
license: "GFDL-1.3-or-later"
categories: ["Electronic design automation"]
revision: 884231
updated: "2026-09-02"
---

# Lattice Diamond

[Lattice Diamond](https://www.latticesemi.com/latticediamond) is a design software for Lattice FPGA architectures.

Arch Linux is not officially supported by [Lattice Diamond](https://www.latticesemi.com), but as happens with other HDL suites like [Xilinx ISE WebPACK](Xilinx_ISE_WebPACK.md) or [Xilinx Vivado](Xilinx_Vivado.md), most of its features can be used with a bit of hacking.

## Installation

[Install](Help/Reading.md#installation-of-packages) [lattice-diamond](https://aur.archlinux.org/packages/lattice-diamond/) (AUR). Note that the installation size is around 4 GB, so generating the package might take some time due to the compression stage. If you want to shorten building the package, edit the PKGBUILD file to avoid compressing it.

### Licensing

You can request a free license to [Lattice Semiconductor](https://www.latticesemi.com/Support/Licensing.aspx) (registration needed). These licenses are node-locked (tied to the MAC of your Ethernet card). Once you have the license file, copy it to `/usr/local/diamond/version/license/license.dat` (make sure you change `version` to the version number installed in your system) to be able to start the Diamond programs.

Note that in case one does have the relevant hardware or wants to uncouple Diamond from it, it is possible to create a dummy Ethernet interface with an arbitrarily chosen MAC address. See [MAC address spoofing#Manually](MAC_address_spoofing.md#manually), or add a new dummy interface like this:

Load the relevant kernel module and create the interface with the MAC address:

```
# modprobe dummy
# ip link add bond0 type dummy
# ifconfig bond0 hw ether 10:22:33:44:55:66
```

Cleanup for after Diamond exits:

```
# ip link delete bond0 type dummy
# rmmod dummy
```

## Troubleshooting

### Place & Route fails

If Place & Route fails with the message `ERROR - par: Switch "-msgsegset" is not allowed.`, try deleting the `promote.xml` file in the root directory of your project and launch it again. It should now run normally.

### Programming with FTDI cables does not work

Programming FPGAs with FTDI chip-based cables will not work if the `ftdi_sio` kernel module is loaded. **After** plugging the programmer run:

```
# rmmod ftdi_sio
```

Now the programmer should work until you re-attach it again (so you must run the command above every time the programmer is plugged).

### Physical Lattice device is not recognized or makes Diamond crash

> **This article or section is out of date.** **Reason:** The `uaccess` tag should be set on all actions except for `remove`.[\[1\]](https://github.com/systemd/systemd/blob/v258/NEWS#L22-L32) (Discuss in [Talk:Lattice Diamond](https://wiki.archlinux.org/title/Talk:Lattice_Diamond))

The "Lattice Diamond 3.9 Installation Notice for Linux" document describes how to manually set up the serial driver but creating the [udev rule](Udev.md#introduction-to-udev-rules) as explained in that document does not work. The following rules should work:

`/etc/udev/rules.d/51-lattice.rules`
```
SUBSYSTEM=="usb", ACTION=="add", ATTRS{idVendor}=="1134", ATTRS{idProduct}=="8001", MODE="0660", TAG+="uaccess", SYMLINK+="lattice-$number"

SUBSYSTEM=="usb", ACTION=="add", ATTRS{idVendor}=="0403", ATTRS{idProduct}=="6010", MODE="0660", TAG+="uaccess", SYMLINK+="ftdi-$number", RUN+="/bin/sh -c 'echo $kernel > /sys/bus/usb/drivers/ftdi_sio/unbind'"
```

### Programmer tool is greyed out in Diamond GUI

It is caused by a missing dependency. Install the [libusb-compat](https://archlinux.org/packages/?name=libusb-compat) package. If it is not sufficient, launch the programmer binary directly to get a report of the missing library (`/usr/local/diamond/3.12/bin/lin64/programmer`).
