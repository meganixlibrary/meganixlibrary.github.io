---
title: "Unified Extensible Firmware Interface/Secure Boot: Checking Secure Boot status"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Unified_Extensible_Firmware_Interface/Secure_Boot#Checking_Secure_Boot_status"
license: "GFDL-1.3-or-later"
aliases: ["Secure Boot"]
categories: ["Boot process"]
revision: 888685
updated: "2026-10-25"
part_of: "Unified_Extensible_Firmware_Interface/Secure_Boot.md"
---

# Unified Extensible Firmware Interface/Secure Boot: Checking Secure Boot status

## Before booting the OS

At this point, one has to look at the firmware setup. If the machine was booted and is running, in most cases it will have to be rebooted.

You may access the firmware configuration by pressing a special key during the boot process. The key to use depends on the firmware. It is usually one of `Esc`, `F2`, `Del` or possibly another `Fn` key. Sometimes the right key is displayed for a short while at the beginning of the boot process. The motherboard manual usually records it. You might want to press the key, and keep pressing it, immediately following powering on the machine, even before the screen actually displays anything.

After entering the firmware setup, be careful not to change any settings without prior intention. Usually there are navigation instructions, and short help for the settings, at the bottom of each setup screen. The setup itself might be composed of several pages. You will have to navigate to the correct place. The interesting setting might be simply denoted by secure boot, which can be set on or off.

## After booting the OS

An easy way to check Secure Boot status on systems using [systemd](../../Systemd.md) is to use [bootctl(1)](https://man.archlinux.org/man/bootctl.1):

> **Note:** There is no need to be using systemd-boot as your boot manager for this command to work, it is more akin to the other \*ctl systemd utilities (localectl, timedatectl...) and will not touch your configuration.

`$ bootctl`
```
System:
      Firmware: UEFI 2.80 (American Megatrends 5.26)
 Firmware Arch: x64
   Secure Boot: enabled (user)
  TPM2 Support: yes
  Measured UKI: yes
  Boot into FW: supported
...
```

Here we see that Secure Boot is enabled and enforced (in user mode); other values are `disabled (setup)` for Setup Mode, `disabled (disabled)` if Secure Boot is disabled and `disabled (unsupported)` if the firmware does not feature Secure Boot.

Another way to check whether the machine was booted with Secure Boot is to use this command:

```
$ od --address-radix=n --format=u1 /sys/firmware/efi/efivars/SecureBoot-8be4df61-93ca-11d2-aa0d-00e098032b8c
```

If Secure Boot is enabled, this command returns `1` as the final integer in a list of five, for example:

```
6  0  0  0  1
```

Note, however, that the kernel may be unaware of Secure Boot (even if it is enabled in the firmware) if an insufficiently capable boot loader is used. This can be verified by checking the kernel messages shortly after the system starts up:

`# journalctl -kg 'secure boot'`
```
kernel: Secure boot disabled
kernel: Secure boot could not be determined
```

The kernel messages will otherwise read `Secure boot enabled`.
