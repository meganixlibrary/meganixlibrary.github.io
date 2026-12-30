---
title: "Security: Physical security"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Security#Physical_security"
license: "GFDL-1.3-or-later"
categories: ["Security", "File systems", "Networking"]
revision: 888759
updated: "2026-10-25"
part_of: "Security.md"
---

# Security: Physical security

Physical access to a computer is root access given enough time and resources. However, a high *practical* level of security can be obtained by putting up enough barriers.

An attacker can gain full control of your computer on the next boot by simply attaching a malicious IEEE 1394 (FireWire), Thunderbolt or PCI Express device as they are given full memory access by default.[\[21\]](https://web.archive.org/web/20210312083421/http://breaknenter.org/2014/09/inception-metasploit-integration/) For Thunderbolt, you can restrict the direct memory access completely or to known devices, see [user device authorization](../Thunderbolt.md#user-device-authorization). For Firewire and PCI Express, there is little you can do from preventing this, or modification of the hardware itself - such as flashing malicious firmware onto a drive. However, the vast majority of attackers will not be this knowledgeable and determined.

[Data-at-rest encryption](storage.md#data-at-rest-encryption) will prevent access to your data if the computer is stolen, but malicious firmware can be installed to obtain this data upon your next log in by a resourceful attacker.

## Locking down BIOS

Adding a password to the BIOS prevents someone from booting into removable media, which is basically the same as having root access to your computer. You should make sure your drive is first in the boot order and disable the other drives from being bootable if you can.

## Boot loaders

It is highly important to protect your [boot loader](../Arch_boot_process.md#boot-loader). An unprotected boot loader can bypass any login restrictions, e.g. by setting the `init=/bin/sh` [kernel parameter](../Kernel_parameters.md) to boot directly to a shell.

### Syslinux

[Syslinux](../Syslinux.md) supports [password-protecting your boot loader](../Syslinux.md#security). It allows you to set either a per-menu-item password or a global boot loader password.

### GRUB

[GRUB](../GRUB.md) supports boot loader passwords as well. See [GRUB/Tips and tricks#Password protection of GRUB menu](../GRUB/Tips_and_tricks.md#password-protection-of-grub-menu) for details. It also has support for [encrypted /boot](../GRUB/configuration.md#encrypted-boot), which only leaves some parts of the boot loader code unencrypted. GRUB's configuration, [kernel](../Kernel.md) and [initramfs](../Arch_boot_process.md#initramfs) are encrypted.

### systemd-boot

[systemd-boot](../Systemd-boot.md) disables editing of kernel parameters when [Secure Boot](physical-security.md#secure-boot) is enabled. Alternatively, you can set [kernel parameters for password protection](../Systemd-boot.md#kernel-parameters-editor-with-password-protection) in systemd-boot for a more traditional password-based option.

## Secure Boot

[Secure Boot](../Unified_Extensible_Firmware_Interface/Secure_Boot.md) is a feature of [UEFI](../Unified_Extensible_Firmware_Interface.md) that allows authentication of the files your computer boots. This helps preventing some [evil maid attacks](https://en.wikipedia.org/wiki/Evil_maid_attack) such as replacing files inside the boot partition. Normally computers come with keys that are enrolled by vendors (OEM). However these can be removed and allow the computer to enter *Setup Mode* which allows the user to enroll and manage their own keys.

The secure boot page guides you through how to set secure boot up by [using your own keys](../Unified_Extensible_Firmware_Interface/Secure_Boot/implementing-secure-boot.md#using-your-own-keys).

## Trusted Platform Module (TPM)

[TPMs](../Trusted_Platform_Module.md) are hardware microprocessors which have cryptographic keys embedded. This forms the fundamental root of trust of most modern computers and allows end-to-end verification of the boot chain. They can be used as internal smartcards, attest the firmware running on the computer and allow users to insert secrets into a tamper-proof and brute-force resistant store.

## Boot partition on removable flash drive

One popular idea is to place the boot partition on a flash drive in order to render the system unbootable without it. Proponents of this idea often use [full-disk encryption](storage.md#data-at-rest-encryption) alongside, and some also use [detached encryption headers](../Dm-crypt/Specialties.md#encrypted-system-using-a-detached-luks-header) placed on the boot partition.

This method can also be merged with [encrypting /boot](../Dm-crypt/Specialties.md#encrypted-boot-and-a-detached-luks-header-on-usb).

## Automatic logout

If you are using [Bash](../Bash.md) or [Zsh](../Zsh.md), you can set `TMOUT` for an automatic logout from shells after a timeout.

For example, the following will automatically log out from virtual consoles (but not terminal emulators in X11):

`/etc/profile.d/shell-timeout.sh`
```
TMOUT="$(( 60*10 ))";
[ -z "$DISPLAY" ] && export TMOUT;
case $( /usr/bin/tty ) in
	/dev/tty[0-9]*) export TMOUT;;
esac
```

If you really want EVERY Bash/Zsh prompt (even within X) to timeout, use:

```
$ export TMOUT="$(( 60*10 ))";
```

Note that this will not work if there is some command running in the shell (eg.: an SSH session or other shell without `TMOUT` support). But if you are using VC mostly for restarting frozen GDM/Xorg as root, then this is very useful.

## Protect against rogue USB devices

The kernel has [settings to deactivate](https://docs.kernel.org/usb/authorization.html) USB ports to protect your computer against rogue USB devices (a.k.a. [BadUSB](https://en.wikipedia.org/wiki/BadUSB), [PoisonTap](https://github.com/samyk/poisontap) or [LanTurtle](https://lanturtle.com/)). They can be set at runtime and automated via [sysctl](../Sysctl.md).

For more control install [USBGuard](../USBGuard.md), which is a software framework implementing basic whitelisting and blacklisting capabilities based on device attributes.

## Volatile data collection

A computer that is powered on may be vulnerable to [volatile data collection](https://web.archive.org/web/20210420075636/https://fedvte.usalearning.gov/courses/CSI/course/videos/pdf/CSI_D01_S05_T01_STEP.pdf). It is a best practice to turn a computer completely off at times it is not necessary for it to be on, or if the computer's physical security is temporarily compromised (e.g. when passing through a security checkpoint).
