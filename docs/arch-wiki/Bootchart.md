---
title: "Bootchart"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Bootchart"
license: "GFDL-1.3-or-later"
categories: ["Boot process"]
revision: 886950
updated: "2026-10-06"
---

# Bootchart

> **This article is being considered for redirection to [Improving performance/Boot process#Analyzing the boot process](Improving_performance/Boot_process.md#analyzing-the-boot-process).** **Notes:** Functionality added into systemd. This fairly dusty article also suggests editing files in /usr, which is horrible. (Discuss in [Talk:Bootchart](https://wiki.archlinux.org/title/Talk:Bootchart))

[Bootchart](https://github.com/ahkok/bootchart) is a handy tool used for profiling the Linux boot sequence, generally used for making your computer boot faster. It consists of the bootchartd daemon, which records and renders a chart of profiling data.

> **Note:** An equivalent of Bootchart is now a part of systemd, see [Improve boot performance#Analyzing the boot process](Improving_performance/Boot_process.md#analyzing-the-boot-process) for details. This page covers the original bootchart and bootchart2 (init daemon) before it was merged.

## Installation

Install the [bootchart](https://aur.archlinux.org/packages/bootchart/) (AUR) package.

## Usage

To make use of bootchart, you have to either set it as the init process in your boot loader. Note that if you start bootchartd manually, you have to stop it manually too. In general, be extra careful with this step.

### Boot loader setup

This generally involves making a copy of the boot option you want to profile and adding `init=/usr/bin/bootchartd` to it. See [kernel parameters](Kernel_parameters.md) for instructions. When started from the boot loader, bootchart will stop when you get to the login prompt.

## Generating a chart

Generating a bootchart involves running `bootchart-render` in a folder to which you have write access. This will generate a `bootchart.png` image with your chart. You will have to have a Java runtime installed and properly set up before you can do this.

### Troubleshooting

Bootchart-render cannot generate a `bootchart.png` image and shows the error message:

```
/var/log/bootchart.tgz not found
```

It mostly means that bootchartd was unable to detect when the booting process was finished. This can happen when you are using different login manager than GDM such as [SLiM](SLiM.md) or entrance. You have to open `/usr/bin/bootchartd` script and append those applications to `exit_proc` variable, for example:

```
# The processes we have to wait for
local exit_proc="gdmgreeter gdm-binary slim"
```

If you are using no login manager, edit the `exit_proc` variable in this way:

```
# The processes we have to wait for
local exit_proc="login"
```

### Example bootcharts

#### Boot in 5 seconds

[LWN Article on fast booting netbooks](https://lwn.net/Articles/299483/)

This article is really awesome and along with a bunch of bootcharts provides some tips on how to boot faster. Some of those improvements are beyond reach of the ordinary user though (patching X.org, kernel, etc.).

## Bootchart2

> **Note:** An alternative to Bootchart is [bootchart2](https://github.com/mmeeks/bootchart). It uses python for generating the final chart instead of a JVM, and only requires: pygtk, git and busybox.

### Running Bootchart2

#### Boot loader setup

This generally involves making a copy of the boot option you want to profile and adding `initcall_debug printk.time=y init=/usr/bin/bootchartd2` to it. See [kernel parameters](Kernel_parameters.md) for instructions. When started from the boot loader, bootchart2 will stop after either a default 120 seconds, or when you get to the login prompt (as opposite). Note that Bootchart2-git can also be run as a **systemd** service, as described in [Improve boot performance#Using bootchart2](Improving_performance/Boot_process.md#using-bootchart2)

#### bootchart2.service

The [bootchart2](https://aur.archlinux.org/packages/bootchart2/) (AUR) package from [AUR](https://wiki.archlinux.org/title/Arch_User_Repository) comes with an undocumented *systemd* service. After you have installed *bootchart2*, [enable](Help/Reading.md#control-of-systemd-units) `bootchart2.service`.

You can visualize the results by opening `/var/log/bootchart.png`, or if you would like more features by launching:

```
$ pybootchartgui -i
```

Read the [bootchart2 documentation](https://github.com/mmeeks/bootchart) for further details on using this version of Bootchart.

#### Configure Bootchart2

##### Stop Bootchartd2 after login

Bootchart2 configuration file can be adjusted:

`/etc/bootchartd2.conf`
```
EXIT_PROC="xterm konsole gnome-terminal metacity mutter compiz ldm icewm-session enlightenment"
```

It can also be left empty for logging to be stopped manually rather than at a predetermined program start.

### Generating a chart

Is as straightforward with Bootchart2 as it is with Bootchart Legacy: After bootup, run

```
$ pybootchartgui -i
```

to get an interactive chart rendering tool. See [Gentoo:Bootchart2](https://wiki.gentoo.org/wiki/Bootchart2) for more information.
