---
title: "Reset lost root password"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Reset_lost_root_password"
license: "GFDL-1.3-or-later"
aliases: ["Password recovery"]
categories: ["System recovery", "Security"]
revision: 807035
updated: "2024-04-29"
---

# Reset lost root password

This guide will show you how to reset a forgotten [root](Users_and_groups.md#overview) password. Several methods are listed to help you accomplish this.

> **Warning:** An attacker could use some of the methods mentioned below to break into your system. No matter how secure the operating system is or how good passwords are, having physical access amounts to loading an alternate OS and exposing your data, unless you use [data-at-rest encryption](Data-at-rest_encryption.md).

## Using sudo

If you have installed [sudo](Sudo.md) and have configured permissions for either the `wheel` group or a user whose password you recall, you can change the root password by running `sudo passwd root`.

## Using the debug shell

1. Append `systemd.debug_shell` to the [kernel parameters](Kernel_parameters.md).
2. This will do a normal boot but start `debug-shell.service` which runs a root shell (`/bin/sh`) on `tty9`. Press `Ctrl+Alt+F9` to access it.
3. Use the [passwd](Users_and_groups.md#user-management) command to create a new password for the root user.
4. When done, [stop](Help/Reading.md#control-of-systemd-units) `debug-shell.service`.

## Using bash as init

1. Append the `init=/bin/bash` [kernel parameter](Kernel_parameters.md) to your boot loader's boot entry.
2. Your root file system is mounted as read-only now, so remount it as read/write: `mount -n -o remount,rw /`.
3. Use the [passwd](Users_and_groups.md#user-management) command to create a new password for the root user.
4. Reboot by typing `reboot -f` and do not lose your password again!

> **Note:** Some keyboards may not be loaded properly by the init system with this method and you will not be able to type anything at the bash prompt. If this is the case, you will have to use another method.

## Using a LiveCD

With a [LiveCD](USB_flash_installation_medium.md) a couple methods are available: change root and use the `passwd` command, or erase the password field entry directly editing the password file. Any Linux capable LiveCD can be used, albeit to change root it must match your installed architecture type. Here we only describe how to reset your password with chroot, since manual editing the password file is significantly more risky.

### Change root

1. Boot the LiveCD and [mount](File_systems.md#mount-a-file-system) the root partition of your main system.
2. Use the `passwd --root MOUNT_POINT USER_NAME` command to set the new password (you will not be prompted for an old one).
3. Unmount the root partition.
4. Reboot, and enter your new password.

## See also

- [How To Reset A Forgotten Root Password With Knoppix](https://www.howtoforge.com/how-to-reset-a-forgotten-root-password-with-knoppix-p2)
- [Early Debug Shell](https://systemd.io/DEBUGGING/#early-debug-shell)
