---
title: "NixOS Installation Guide"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/NixOS_Installation_Guide"
license: "MIT"
updated: "2026-03-22"
revision: 30911
categories: ["Guide", "Deployment", "NixOS"]
aliases: ["How to install NixOS from Linux", "Installation guide", "Installing NixOS from a USB stick", "NixOS installation guide"]
---

# NixOS Installation Guide

This guide serves as a companion guide for the [official manual](https://nixos.org/nixos/manual/index.html#ch-installation). It describes installation of [NixOS](NixOS.md) as a complete operating system. For instructions on installing [Nix](Nix.md) within an existing operating system, refer to the [Nix Installation Guide](Nix_Installation_Guide.md).

In addition to covering the steps from the official manual, it provides known good instructions for common use cases. When there is a discrepancy between the manual and this guide, the supported case is the one described in the manual.

## Installation target

NixOS can be installed on an increasing variety of hardware:

- regular (Intel or AMD) desktop computers, laptops or physically accessible servers, covered on this page
- SBCs (like the Raspberry Pis) and other ARM boards, see [NixOS on ARM](NixOS_on_ARM.md)
- cloud and remote servers, see [NixOS friendly hosters](NixOS_friendly_hosters.md)

## Installation method

NixOS, as with most Linux-based operating systems, can be installed in different ways.

1. The classic way, booting from the installation media. (Described below.)
2. [Booting the media from an existing Linux installation](Installing_from_Linux.md)

## Making the installation media

Since NixOS 14.11 the installer ISO is hybrid. This means it is bootable on both CD and USB drives. It also boots on EFI systems, like most modern motherboards and apple systems. The following instructions will assume the standard way of copying the image to a USB drive. When using a CD or DVD, the usual methods to burn to disk should work with the iso.

### "Burning" to USB drive

First, download a [NixOS ISO image](https://nixos.org/download.html#nixos-iso) or [create a custom ISO](Creating_a_NixOS_live_CD.md). Then plug in a USB stick large enough to accommodate the image. Then follow the platform instructions:

#### From Linux

1. Find the right device with `lsblk` or `fdisk -l`. Replace `/dev/sdX` with the proper device in the following steps.
2. Copy to device: `cp nixos-xxx.iso /dev/sdX`

> **Note:** do not use /dev/sdX1 or partitions of the disk, use the whole disk /dev/sdX.

Writing the disk image with `dd if=nixos.iso of=/dev/sdX bs=4M status=progress conv=fdatasync` also works.

#### From macOS

1. Find the right device with `diskutil list`, let's say `diskX`.
2. Unmount with `diskutil unmountDisk diskX`.
3. Burn with: `sudo dd if=path_to_nixos.iso of=/dev/diskX`

> **Tip:** Using `rdiskX` instead of `diskX` can makes a large speed difference. You can check the write speed with `iostat 2` in another terminal.

#### From Windows

1. Download [USBwriter](http://sourceforge.net/projects/usbwriter/).
2. Start USBwriter.
3. Choose the downloaded ISO as 'Source'
4. Choose the USB drive as 'Target'
5. Click 'Write'
6. When USBwriter has finished writing, safely unplug the USB drive.

### Alternative installation media instructions

The previous methods are the supported methods of making the USB installation media.

Those methods are also documented, they can allow using the USB drive to boot multiple distributions. This is not supported, your mileage may vary.

- [Using Unetbootin](NixOS_Installation_Guide/Unetbootin.md)
- [Manual USB Creation](NixOS_Installation_Guide/Manual_USB_Creation.md)
- [multibootusb](NixOS_Installation_Guide/multibootusb.md)

## Booting the installation media

> **This article or section needs to be expanded.**

The installation media is hybrid and is capable of booting in both legacy BIOS mode and [UEFI](UEFI.md) mode.

Whatever mode is used to boot the installation media, your motherboard or computer's configuration may need to be changed to allow booting from a Optical Disk Drive (for CD/DVD) or an external USB drive.

### Legacy bios boot

This is the only boot possible on machines lacking EFI/UEFI.

### UEFI boot

The EFI bootloader of the installation media is not signed and is not using a signed shim to boot. This means that Secure Boot will need to be disabled to boot.

## Connecting to the internet

The installation will **definitely** need a working internet connection. It is possible to install without one, but the available set of packages is limited.

### Wired

For network interfaces supported by the kernel, DHCP resolution should already have happened once the shell is available.

## Tethered (Internet Sharing)

If you can not connect to the internet via cable or wifi, you may use smartphone's tethering capability to share internet. Depending on your smartphones capabilities, only stock kernel drivers may be required which can help providing a working network connection.

### Wireless

[NetworkManager](NetworkManager.md) is installed on the graphical ISO, meaning that it is possible to use `nmtui` on the command line to connect to a network.

Using the "Applications" tab at top left or the launcher bar at bottom, choose a terminal application and from there launch `nmtui`. This will allow you to 'activate' a (wireless) connection - your local SSIDs should be visible in the list, else you can add a new connection.  When the wireless connection is active and you have tested it, it is likely the install app which launched on startup has not detected the new connection.  Close down the install app, and reopen it from the launcher bar at the bottom of the screen.  This should then find the new connection and proceed.

On the minimal ISO, or if you are more familiar with [wpa_supplicant](Wpa_supplicant.md) then you can also run `wpa_passphrase ESSID | sudo tee /etc/wpa_supplicant.conf`, then enter your password and `systemctl restart wpa_supplicant`.

The minimal OS wifi may also be set up using `nmcli`: `nmcli device wifi connect ESSID password PASSWORD`

## Partitioning

To partition the persistent storage run `sudo fdisk /dev/diskX` and follow instructions for MBR or (U)EFI. To determine which mode you are booted into, run:

```console
$ [ -d /sys/firmware/efi/efivars ] && echo "UEFI" || echo "Legacy"
```

A very simple example setup is given here.

### Legacy Boot (MBR)

- o (dos disk label)
- n new
- p primary (4 primary in total)
- 1 (partition number \[1/4\])
- 2048 first sector (alignment for performance)
- +500M last sector (boot sector size)
- rm signature (Y), if ex. => warning of overwriting existing system, could use wipefs
- n
- p
- 2
- default (fill up partition)
- default (fill up partition)
- w (write)

### UEFI

- g (gpt disk label)
- n
- 1 (partition number \[1/128\])
- 2048 first sector
- +500M last sector (boot sector size)
- t
- 1 (EFI System)
- n
- 2
- default (fill up partition)
- default (fill up partition)
- w (write)

### Format partitions

The example below uses the [ext4](Ext4.md) filesystem format. If you wish to use other filesystem formats such as [Btrfs](Btrfs.md) or [ZFS](ZFS.md):

- [Bcachefs#NixOS installation on bcachefs](Bcachefs.md#nixos-installation-on-bcachefs)
- [Btrfs#Installation of NixOS on btrfs](Btrfs.md#installation-of-nixos-on-btrfs)
- [LVM#Basic Setup](LVM.md#basic-setup)
- [ZFS#Simple NixOS ZFS on root installation](ZFS.md#simple-nixos-zfs-on-root-installation)

This is useful for having multiple setups and makes partitions easier to handle

```console
$ lsblk # lists current system block devices
# mkfs.fat -F 32 -n boot /dev/sdX1
# mkfs.ext4 /dev/sdX2 -L nixos
# mount /dev/disk/by-label/nixos /mnt
# mkdir -p /mnt/boot
# mount /dev/disk/by-label/boot /mnt/boot
```

## NixOS configuration

NixOS is configured through a [declarative configuration](NixOS.md#declarative-configuration) file. To generate a default config file, run [nixos-generate-config](Nixos-generate-config.md):

```console
# nixos-generate-config --root /mnt
# nano /mnt/etc/nixos/configuration.nix
```

For information on working with a system configuration, see [NixOS system configuration](NixOS_system_configuration.md). For desktop-specific configurations, see [NixOS as a desktop](NixOS_as_a_desktop.md).

Most essential changes:

- keyboard layout, ie [`services.xserver.xkb.layout`](Keyboard_Layout_Customization.md)
- [networking](Networking.md) (wifi), see below for fix if it breaks
- install [editor](https://wiki.nixos.org/wiki/Category:Text_Editor) to edit the configuration

The self-documenting NixOS options can be searched with [NixOS options search](https://search.nixos.org/options).

### Swap file

For additional methods of configuring swap, see [Swap](Swap.md). The following example demonstrates how to create and enable a [swap file](Swap.md#swap-file):

`/mnt/etc/nixos/configuration.nix`
```nix
  swapDevices = [{
    device = "/var/lib/swapfile";
    size = 16*1024; # 16 GB
  }];
```

### Bootloader

NixOS supports multiple [bootloaders](Bootloader.md) such as [GNU GRUB](GNU_GRUB.md) and [Systemd/boot](Systemd/boot.md).

Systemd-boot is the recommended bootloader. The following example demonstrates how to enable systemd-boot in your configuration:

`/mnt/etc/nixos/configuration.nix`
```nix
  boot.loader.systemd-boot.enable = true;
```

You may also wish to configure [Secure Boot](Secure_Boot.md).

### Users

For information on creating and managing users, see [User management](User_management.md) and the [NixOS Manual: Chapter - Package Management](https://nixos.org/manual/nixos/stable/#sec-user-management). See an example below:

`/mnt/etc/nixos/configuration.nix`
```nix
  users.users.alice = {
    isNormalUser = true;
    initialPassword = "pw123";
  };
```

## NixOS installation

```console
# cd /mnt
# nixos-install
```

after installation: Run `passwd` to change user password.

if internet broke/breaks, try one of the following:

```console
# nixos-rebuild switch --option substitute false # no downloads
# nixos-rebuild switch --option binary-caches "" # no downloads
```

- wpa_supplicant flags to connect to wifi

---

## Additional notes for specific hardware

These are collected notes or links for specific hardware issues.

- Blog post how to install NixOS on a [Dell 9560](http://grahamc.com/blog/nixos-on-dell-9560)
- Brand servers may require extra kernel modules be included into initrd (`boot.initrd.extraKernelModules` in configuration.nix) For example HP Proliant needs "hpsa" module to see the disk drive.
