---
title: "Parallels Desktop"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Parallels_Desktop"
license: "GFDL-1.3-or-later"
aliases: ["Parallels"]
categories: ["Hypervisors"]
revision: 871512
updated: "2026-04-18"
---

# Parallels Desktop

**Related articles**

- [VMware](VMware.md)
- [VirtualBox](VirtualBox.md)

[Parallels Desktop](https://www.parallels.com/products/desktop) is a hypervisor for macOS which allows users to install a variety of operating systems as "virtual machines" (guests) on the host system, reducing the need for managing multiple physical machines. A more complete description on virtualization can be found at [Wikipedia](https://en.wikipedia.org/wiki/Hardware_virtualization).

## Installation of Arch as a guest

Parallels Desktop supports Linux guests out of the box, but only offers support for a few Linux distributions - excluding Arch Linux. This means the installation of Parallels tools have not been tested by the vendor, and requires some manual intervention to work under Arch. If you do not wish to use Parallels tools, installation is as simple as choosing "other linux" when creating a new virtual machine and proceeding as you would on any real machine.

### Parallels Desktop on an Apple Mac x86_64 hardware

In addition to the instructions below, there is an installation guide for Arch Linux in [Parallels Knowledgebase](https://kb.parallels.com/en/124124).

### Parallels Desktop on an Apple Mac M1 and higher

You can use the [Archboot](https://archboot.com) **aarch64** images to install a VM as you like it.

If you want a plain image right to start: [Download VM](https://pkgbuild.com/~tpowa/parallels), for login information please look at the [Readme](https://pkgbuild.com/~tpowa/parallels/Readme.txt)

## Parallels tools

### Overview

To improve interoperability between the host and the guest operating systems, Parallels provides a package called "Parallels tools" which contains kernel modules and userspace utilities. See [Parallels Tools Overview](https://download.parallels.com/desktop/v6/docs/en/Parallels_Desktop_Users_Guide/22272.htm) for a list of its features.

This article assumes users want to make full use of the tools, including Xorg configuration. If you are running a headless server, you can skip over the sections relating to X.

When referring to the version of parallel tools the form is \<Parallels.Version>.\<Tools Version>. For example: 9.0.24237.1028877 corresponds to Parallels version 9.0.24237 with tools version 1028877

### Configuring Xorg

The Parallels tools installer will take care of configuring Xorg, so just follow the instructions at [Xorg](Xorg.md) to install the relevant packages on your system. Install the [xf86-video-vesa](https://archlinux.org/packages/?name=xf86-video-vesa) package to use the vesa driver.

### Preparing dependencies

You need to install standard build utilities [gcc](https://archlinux.org/packages/?name=gcc), [dkms](https://archlinux.org/packages/?name=dkms) and [linux-headers](https://archlinux.org/packages/?name=linux-headers).

### Installing Parallels tools

> **This article or section is out of date.** **Reason:** Those kernel versions are outdated and not the LTS kernel. Are the patching instructions still relevant? (Discuss in [Talk:Parallels Desktop](https://wiki.archlinux.org/title/Talk:Parallels_Desktop))

Choose "install Parallels Tools" from the "Virtual Machine" menu. Parallels Tools are located on a cd-image, which will be connected to your virtual machine. You have to mount it first:

```
$ mount /dev/cdrom /mnt/cdrom
```

Now you can proceed to install Parallels tools using the installation script as follows:

```
$ cd /mnt/cdrom
$ ./install
```

Parallels tools work **fine** out of the box in most cases, but sometimes you need to patch it:

| Liunx Kernel | Parallels Desktop | [Parallels Tools](Parallels_Desktop.md#parallels-tools) | Work out of box |
|---|---|---|---|
| 5.17 | 17.1.4 | 51567 | Yes |
| 5.18 | 17.1.4 | 51567 | No |
| 5.18 | 18.0.0 | 53049 | Yes |

If you have Parallels Desktop 17.1.4 but installed a VM with kernel version 5.18 (check with `uname -a`), follow the troubleshooting section below:

#### Troubleshooting: Patch Parallels 17 to support Kernel 5.18

Choose "install Parallels Tools" from the "Virtual Machine" menu. Parallels Tools are located on a cd-image, which will be connected to your virtual machine.

You need root permission in this process. Become root user, then mount the Tools virtual CD in your Linux VM:

```
$ su
$ mount /dev/cdrom /mnt
```

Copy the full CD directory to home directory and rename it to `prl-tools-build`:

```
$ cp -R /mnt ~
$ cd ~
$ mv mnt prl-tools-build
```

Download the community patch, then prepare `kmods/` to be patched::

```
$ wget https://raw.githubusercontent.com/wegank/nixos-config/7b89b4c6d1a87c83f10aa5d0f96fe0229795056e/hardware/parallels-unfree/prl-tools.patch
$ cd ~/prl-tools-build/kmods
$ tar zxf prl_mod.tar.gz
$ rm prl_mod.tar.gz
```

Apply the patch, then install:

```
$ cd ~/prl-tools-build
$ patch -p1 < prl-tools.patch
$ cd kmods
$ tar zcf prl_mod.tar.gz *
$ cd ~/prl-tools-build
$ ./install
```

(See [this thread](https://forum.parallels.com/threads/patch-support-for-kernel-5-18-parallel-tools-17-1-4-51567.357611/) for a community-provided patch from Parallels forum.) (See [this thread](https://forum.parallels.com/threads/tools-patch-procedure.351669/) for a step-by-step instruction on how to apply any Parallels Tools patch provided in the forum.)

### Using the tools

#### Sharing folders

- You can specify which folders on your hosts system you would like to share with your guests under "virtual machine > configuration > sharing".
- The folder will appear at `/mnt/psf`.

#### Dynamic Display Resolution

A very helpful tool is `prlcc`. It changes the resolution of the display (in the guest - not the host) automatically when your resize your window. If this tool is not running, the contents of the window gets stretched or shrunken. prlcc is usually started automatically and runs in the background. If not, run the following (or place it in a configuration file like `/etc/X11/xinit/xinitrc.d/90-prlcc`):

```
$ prlcc &
```

#### Synchronize clipboard

The tool `prlcp` can be run to synchronize the clipboard between guest and host. Like the previous tool, if it is not executed automatically, it is recommended to start it in a configuration file like `.xinitrc`:

```
$ prlcp &
```

### Future work

In general, updating system packages like the linux kernel or Xorg can break Parallels tools and you will need to re-install them. In some cases, new packages will be incompatible with the tools and they will stop working - in that case you will need to roll back the newly installed packages and wait until Parallels releases a new product build before updating your guest (in the hope they have resolved any previous incompatibilities).

## See also

- [Wikipedia:Parallels Desktop for Mac](https://en.wikipedia.org/wiki/Parallels_Desktop_for_Mac) – Parallels Desktop for Mac page in Wikipedia
- [Parallels Desktop Official Website](https://www.parallels.com/products/desktop/)
- [Parallels Knowledge Base](https://kb.parallels.com/)
- [Parallels Forums](https://forum.parallels.com/)
- [Parallels Desktop User Guide v17](https://download.parallels.com/desktop/v17/docs/en_US/Parallels%20Desktop%20User's%20Guide.pdf)
