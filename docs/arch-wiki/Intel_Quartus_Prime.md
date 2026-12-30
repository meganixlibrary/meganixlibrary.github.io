---
title: "Intel Quartus Prime"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Intel_Quartus_Prime"
license: "GFDL-1.3-or-later"
categories: ["Electronic design automation"]
revision: 871143
updated: "2026-04-13"
---

# Intel Quartus Prime

From the [Intel Quartus Prime overview](https://www.intel.com/content/www/us/en/software/programmable/quartus-prime/overview.html):

The revolutionary Intel® Quartus® Prime Design Software includes everything you need to design for Intel® FPGAs, SoCs, and complex programmable logic device (CPLD) from design entry and synthesis to optimization, verification, and simulation.

This article focuses on the following Intel FPGA software components:

- Quartus Prime Lite
  - Intel FPGA Download Cable (II)
- Questa-Intel FPGA Edition — included with Quartus Prime Lite Edition

> **Note:**
> - Intel Quartus Prime was previously [called Altera Quartus Prime](https://en.wikipedia.org/wiki/Intel_Quartus_Prime).
> - Intel FPGA Download Cable was [formerly known as USB-Blaster](https://www.intel.com/content/www/us/en/programmable/support/support-resources/download/drivers/dri-usb_b-lnx.html).
> - ModelSim-Intel FPGA (Starter) Edition was [discontinued and replaced by Questa](https://www.intel.com/content/www/us/en/software/programmable/quartus-prime/model-sim.html).

## Installation

Quartus Prime Lite and Questa can be [installed](Help/Reading.md#installation-of-packages) with the [quartus-free](https://aur.archlinux.org/packages/quartus-free/) (AUR) meta-package. This meta-package will also install device support for every supported device family. To save on disk space once the package is built, you can install only the necessary components. For example:

- [quartus-free-quartus](https://aur.archlinux.org/packages/quartus-free-quartus/) (AUR) for Quartus Prime Lite
- [quartus-free-questa](https://aur.archlinux.org/packages/quartus-free-questa/) (AUR) for Questa

*quartus-free-quartus* requires *quartus-free-devinfo*, which is provided by any one of the [packages with a quartus-free-devinfo- prefix](https://aur.archlinux.org/packages/?K=quartus-free-devinfo-). For example, install the [quartus-free-devinfo-cyclonev](https://aur.archlinux.org/packages/quartus-free-devinfo-cyclonev/) (AUR) dependency if you have a Cyclone V FPGA.

Quartus II 13.0 Web Edition is "the last version to support Cyclone II and earlier FPGAs", so install *quartus-free* if support for such devices is needed or [quartus-130](https://aur.archlinux.org/packages/quartus-130/) (AUR) for the SP1 Subscription Edition.

Unlike ModelSim, Questa [requires a valid license file even for the free version](https://aur.archlinux.org/packages/quartus-free/#comment-835325). Those who do not wish to provide one can install the last version of ModelSim ([modelsim-intel-starter](https://aur.archlinux.org/packages/modelsim-intel-starter/) (AUR)) instead.

*quartus-free-quartus* uses files in `/etc/profile.d/` to extend the `PATH` environment variable, so log into a new session to make commands like **quartus_sh** available.

Being in the `plugdev` group to program an FPGA (via the USB-Blaster) is [optional](https://aur.archlinux.org/packages/quartus-free/#comment-835325); logged in users are always allowed access.

## Usage

Run Quartus Prime Lite by running `quartus` or selecting its [desktop entry](Desktop_entries.md). Use the *quartus_sh* utility to run Quartus Prime Shell. See `quartus_sh --help` for more information.

Run ModelSim by running `vsim` or selecting its desktop entry. See `vsim -help` for more information.

## Standard Edition license validation

Configuring the path to your Quartus Prime Standard Edition license file from the Quartus Prime settings interface is not enough for successful license validation. The license validation routine looks for your MAC address on interface `eth0`, the traditional name for your [Ethernet](Network_configuration/Ethernet.md) controller. However, [network interfaces](Network_configuration.md#network-interfaces) use predictable names by default—these can vary from machine to machine. Thus, the expected `eth0` name *must* be retained by following [Network configuration#Revert to traditional interface names](Network_configuration.md#revert-to-traditional-interface-names).

Alternatively, a dummy `eth0` network interface can be dynamically created by [systemd-networkd](Systemd-networkd.md) at boot. This may be desirable for systems without a wired Ethernet adapter. Create the following file (where `hostname` is your machine's [hostname](Network_configuration.md#set-the-hostname)):

`/etc/systemd/network/25-dummy.netdev`
```
[Match]
Host=hostname

[NetDev]
Name=eth0
Kind=dummy
MACAddress=MAC_address
```

Ensure `systemd-networkd.service` is [started/enabled](Help/Reading.md#control-of-systemd-units) afterwards.

See also related articles on the [Intel Knowledge Base](https://www.intel.com/content/www/us/en/programmable/support/support-resources/knowledge-base/kdb-filter.html):

- [Why does my Quartus/OpenCL license not work on Red Hat 7.x?](https://www.intel.com/content/altera-www/global/en_us/index/support/support-resources/knowledge-base/embedded/2017/why-quartus-opencl-license-doesnt-work-on-centos-7-x-.html)
- [Why does OpenCL node locked license not work with multiple ethernet port?](https://www.intel.com/content/altera-www/global/en_us/index/support/support-resources/knowledge-base/solutions/rd06112013_373.html)

## Education license

### Generating license

You can get the licenses you need from: <https://www.intel.com/content/www/us/en/my-intel/fpga-sslc-sign-in.html> You first need to register to get access. Use Student as Profession. When you have access, sign in and select "Sign up for Evaluation of Free Licenses" You need to generate two license files.

### Choosing right license

Select "Questa\*-Intel® FPGA Starter Edition SW-QUESTA". Edit "# of Sets" to 1 and click "Get license". Select +New Computer (if this is your first time here) and fill in the following using a computer name of your choice and yourself as Primary Admin.

Select Computer Type -> NIC ID

Computer ID -> your MAC address

You find your computer’s NIC ID (Physical address without ‘:‘) using the "Terminal" and typing `ip link`. This number should then replace 123456789ABC in Computer ID fields. Then click on "Generate License".

You will now receive an email with two license file. You might want to put them in the Quartus program directory, e.g., under "licenses".

### Setting up environment variable

You need three variables: MGLM_LICENSE_FILE, LM_LICENSE_FILE and LS_LICENSE_FILE

For MGLM_LICENSE_FILE and LS_LICENSE_FILE, you need to bind them to the file with the larger content. For LM_LICENSE_FILE, you need to bind this to the smaller file.

you can bind these in a lot of different ways. But one way to do this is add the following to the /etc/environment :

`cat /etc/environment`
```
export MGLM_LICENSE_FILE=Path to the larger license
export LS_LICENSE_FILE=Path to the larger license
export LM_LICENSE_FILE=Path to the smaller license
```

### Enabling Eclipse and NIOS IDE

Follow this guide from intel. And disregard step "6)" where it mentions an .exe file

<https://www.intel.com/content/www/us/en/docs/programmable/683525/21-3/linux-installation.html>

## Troubleshooting

### Gray window

Some of the built-in editors in Quartus Prime such as IP editors and *Tools > Platform Designer* (aka Qsys) only show a blank window with [Xmonad](Xmonad.md) or [Sway](Sway.md).

See [Java#Gray window, applications not resizing with WM, menus immediately closing](Java.md#gray-window-applications-not-resizing-with-wm-menus-immediately-closing) for the solutions.

### USB-Blaster not working

Run `jtagconfig` and depending on the output:

#### No JTAG hardware available

If the device is listed by `lsusb`, restart `jtagd` as root [\[1\]](https://www.intel.com/content/www/us/en/programmable/support/support-resources/knowledge-base/embedded/2018/why-do-i-get-the-error-no-jtag-hardware-available-when-running-j.html):

```
# killall -9 jtagd
# jtagd
```

#### JTAG chain broken

```
1) USB-Blaster [3-2]
  Unable to read device chain - JTAG chain broken
```

Perform the steps under the "Linux" section in <https://web.archive.org/web/20251010093308/https://ecen3350.rocks/static/usb-blaster.pdf>. Note that the Arch Linux path to `quartus/bin` in step 3 should be as follows:

```
/opt/intelFPGA/PKGBUILD_mainver/quartus/bin
```

Steps 3 and 5 should also be performed with root privileges.

Another possible cause may be a missing 32-bit version of `libudev.so` [\[2\]](https://web.archive.org/web/20241210051220/https://www-acc.gsi.de/wiki/Timing/QuartusInstallUbuntu1404#Installing_the_USB_Blaster). [lib32-systemd](https://archlinux.org/packages/?name=lib32-systemd) provides this shared object, so make sure it is installed. (This should already be the case since it is a transitive dependency of [quartus-free-quartus](https://aur.archlinux.org/packages/quartus-free-quartus/) (AUR).)

If the error still persists, try installing [lib32-libudev0-shim](https://aur.archlinux.org/packages/lib32-libudev0-shim/) (AUR).

#### Error when scanning hardware - Server error

```
Connecting to server(s) [........          ]
Error when scanning hardware - Server error
```

A workaround is to edit `/etc/jtagd.conf` or `~/.jtagd.conf` (depending on whether you want to run `jtagd` as root or as an unprivileged user) to include the following line:

```
Password = "changeme";
```

Add the server afterwards:

```
$ jtagconfig --addserver 127.0.0.1 changeme
```

If problems still persist, try restarting `jtagd`:

```
# killall -9 jtagd
$ jtagd
```

### ModelSim

#### Failure to access library 'work'

The following error may be encountered when running a simulation in a new directory:

```
Error: (vcom-19) Failed to access library 'work' at "work". 
```

This can be resolved by creating the `work` directory from the ModelSim console [\[3\]](https://jackeyblog.blogspot.com/2005/07/note-myself-modelsim-failed-to-access.html):

```
ModelSim> vlib work
```

#### Unreachable host

ModelSim may crash with the following error when trying to start a simulation:

```
Error: couldn't open socket: host is unreachable
Trouble making server.
```

This can be resolved by adding [hosts(5)](https://man.archlinux.org/man/hosts.5) entries for `localhost` as specified in [Network configuration#Local network hostname resolution](Network_configuration.md#local-network-hostname-resolution).

## See also

- [Wikipedia:Intel Quartus Prime](https://en.wikipedia.org/wiki/Intel_Quartus_Prime)
- [Intel FPGA Support Resources](https://www.intel.com/content/www/us/en/programmable/support/support-resources.html)
- [Intel FPGA Software Installation and Licensing](https://www.intel.com/content/www/us/en/programmable/documentation/esc1425946071433.html)
