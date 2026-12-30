---
title: "GRUB: Troubleshooting"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/GRUB#Troubleshooting"
license: "GFDL-1.3-or-later"
aliases: ["GRUB2", "Grub"]
categories: ["Boot loaders", "GNU"]
revision: 887250
updated: "2026-10-08"
part_of: "GRUB.md"
---

# GRUB: Troubleshooting

## os-prober runs slow in grub-mkconfig

Remember to mount all your bootable partitions before running `grub-mkconfig`. Also read the note in [#Detecting other operating systems](configuration.md#detecting-other-operating-systems).

## Unsupported file systems

In case that GRUB does not support the root file system, an alternative `/boot` partition with a supported file system must be created. In some cases, the development version of GRUB [grub-git](https://aur.archlinux.org/packages/grub-git/) (AUR) may have native support for the file system.

If GRUB is used with an unsupported file system it is not able to extract the [UUID](../Persistent_block_device_naming.md#by-uuid) of your drive so it uses classic non-persistent `/dev/sdXx` names instead. In this case you might have to manually edit `/boot/grub/grub.cfg` and replace `root=/dev/sdXx` with `root=UUID=XXXXXXXX-XXXX-XXXX-XXXX-XXXXXXXXXXXX`. You can use the `blkid` command to get the UUID of your device, see [Persistent block device naming](../Persistent_block_device_naming.md).

While GRUB supports [F2FS](../F2FS.md) since version 2.0.4, it cannot correctly read its boot files from an F2FS partition that was created with the `extra_attr` flag enabled.

## Enable debug messages

> **Note:** This change is overwritten when [#Generate the main configuration file](configuration.md#generate-the-main-configuration-file).

Add:

```
set pager=1
set debug=all
```

to `grub.cfg`.

## msdos-style error message

```
grub-setup: warn: This msdos-style partition label has no post-MBR gap; embedding will not be possible!
grub-setup: warn: Embedding is not possible. GRUB can only be installed in this setup by using blocklists.
            However, blocklists are UNRELIABLE and its use is discouraged.
grub-setup: error: If you really want blocklists, use --force.
```

This error may occur when you try installing GRUB in a VMware container. Read more about it [here](https://bbs.archlinux.org/viewtopic.php?pid=581760#p581760). It happens when the first partition starts just after the MBR (block 63), without the usual space of 1 MiB (2048 blocks) before the first partition. Read [#Master Boot Record (MBR) specific instructions](bios-systems.md#master-boot-record-mbr-specific-instructions)

## UEFI

### Common installation errors

- An error that may occur on some UEFI devices is `Could not prepare Boot variable: Read-only file system`. You have to remount `/sys/firmware/efi/efivars` with read-write enabled.
  ```
  # mount -o remount,rw,nosuid,nodev,noexec --types efivarfs efivarfs /sys/firmware/efi/efivars
  ```

  See the [Gentoo Wiki](https://wiki.gentoo.org/wiki/Handbook:AMD64/Installation/Bootloader#Install) on installing the [boot loader](../Arch_boot_process.md#boot-loader).
- If you have a problem running *grub-install* with *sysfs* or *procfs* and it says you must run `modprobe efivarfs` try [mounting the efivarfs](../Unified_Extensible_Firmware_Interface.md#mount-efivarfs) with the command above.
- Without `--target` or `--directory` option, grub-install cannot determine for which firmware to install. In such cases `grub-install` will print `source_dir does not exist. Please specify --target or --directory`.
- If after running grub-install you get `error: esp doesn't look like an EFI partition`, then the partition is most likely not [FAT32](../FAT.md) formatted.

### Create a GRUB entry in the firmware boot manager

`grub-install` automatically tries to create a menu entry in the boot manager. If it does not, then see [UEFI#efibootmgr](../Unified_Extensible_Firmware_Interface.md#efibootmgr) for instructions to use `efibootmgr` to create a menu entry. However, the problem is likely to be that you have not booted your CD/USB in UEFI mode, as in [Installation guide#Verify the boot mode](https://wiki.archlinux.org/title/Installation_guide#Verify_the_boot_mode).

As another example of creating a GRUB entry in the firmware boot manager, consider `efibootmgr -c`. This assumes that `/dev/sda1` is the EFI System Partition, and is mounted at `/boot/efi`. Which are the default behavior of `efibootmgr`. It creates a new boot option, called "Linux", and puts it at the top of the boot order list. Options may be passed to modify the default behavior. The default OS Loader is `\EFI\arch\grub.efi`.

### Drop to rescue shell

If GRUB loads but drops into the rescue shell with no errors, it can be due to one of these two reasons:

- It may be because of a missing or misplaced `grub.cfg`. This will happen if GRUB UEFI was installed with `--boot-directory` and `grub.cfg` is missing,
- It also happens if the boot partition, which is hardcoded into the `grubx64.efi` file, has changed.

### GRUB UEFI not loaded

An example of a working UEFI:

`# efibootmgr -u`
```
BootCurrent: 0000
Timeout: 3 seconds
BootOrder: 0000,0001,0002
Boot0000* GRUB HD(1,800,32000,23532fbb-1bfa-4e46-851a-b494bfe9478c)File(\EFI\GRUB\grubx64.efi)
Boot0001* Shell HD(1,800,32000,23532fbb-1bfa-4e46-851a-b494bfe9478c)File(\shellx64.efi)
Boot0002* Festplatte BIOS(2,0,00)P0: SAMSUNG HD204UI
```

If the screen only goes black for a second and the next boot option is tried afterwards, according to [this post](https://bbs.archlinux.org/viewtopic.php?pid=981560#p981560), moving GRUB to the partition root can help. The boot option has to be deleted and recreated afterwards. The entry for GRUB should look like this then:

```
Boot0000* GRUB HD(1,800,32000,23532fbb-1bfa-4e46-851a-b494bfe9478c)File(\grubx64.efi)
```

### Default/fallback boot path

Some UEFI firmwares (e.g. MSI motherboards) require a bootable file at a known location before they will show UEFI NVRAM boot entries. If this is the case, `grub-install` will claim `efibootmgr` has added an entry to boot GRUB, however the entry will not show up in the VisualBIOS boot order selector. The solution is to install GRUB at the default/fallback boot path:

```
# grub-install --target=x86_64-efi --efi-directory=esp --removable
```

Alternatively you can move an already installed GRUB EFI executable to the default/fallback path:

```
# mv esp/EFI/grub esp/EFI/BOOT
# mv esp/EFI/BOOT/grubx64.efi esp/EFI/BOOT/BOOTX64.EFI
```

## Invalid signature

If trying to boot Windows results in an "invalid signature" error, e.g. after reconfiguring partitions or adding additional hard drives, (re)move GRUB's device configuration and let it reconfigure:

```
# mv /boot/grub/device.map /boot/grub/device.map-old
# grub-mkconfig -o /boot/grub/grub.cfg
```

`grub-mkconfig` should now mention all found boot options, including Windows. If it works, remove `/boot/grub/device.map-old`.

## Boot freezes

If booting gets stuck without any error message after GRUB loading the kernel and the initial ramdisk, try removing the `add_efi_memmap` kernel parameter.

## Arch not found from other OS

Some have reported that other distributions may have trouble finding Arch Linux automatically with `os-prober`. If this problem arises, it has been reported that detection can be improved with the presence of `/etc/lsb-release`. This file and updating tool is available with the package [lsb-release](https://archlinux.org/packages/?name=lsb-release).

## Warning when installing in chroot

When installing GRUB on a LVM system in a chroot environment (e.g. during system installation), you may receive warnings like

```
/run/lvm/lvmetad.socket: connect failed: No such file or directory
```

or

```
WARNING: failed to connect to lvmetad: No such file or directory. Falling back to internal scanning.
```

This is because `/run` is not available inside the chroot. These warnings will not prevent the system from booting, provided that everything has been done correctly, so you may continue with the installation.

## GRUB loads slowly

GRUB can take a long time to load when disk space is low. Check if you have sufficient free disk space on your `/boot` or `/` partition when you are having problems. This can also happen when running certain GRUB themes.

## error: unknown filesystem

GRUB may output `error: unknown filesystem` and refuse to boot for a few reasons. If you are certain that all [UUIDs](../Persistent_block_device_naming.md#by-uuid) are correct and all filesystems are valid and supported, it may be because your [BIOS Boot Partition](bios-systems.md#guid-partition-table-gpt-specific-instructions) is located outside the first 2 TiB of the drive [\[3\]](https://bbs.archlinux.org/viewtopic.php?id=195948). Use a partitioning tool of your choice to ensure this partition is located fully within the first 2 TiB, then reinstall and reconfigure GRUB.

This error might also be caused by an [ext4](../Ext4.md) filesystem having unsupported features set:

- `large_dir` - unsupported.
- `metadata_csum_seed` - will be supported in GRUB 2.11 ([commit](https://git.savannah.gnu.org/cgit/grub.git/commit/?id=7fd5feff97c4b1f446f8fcf6d37aca0c64e7c763)).

> **Warning:** Make sure to check GRUB support for new [file system](../File_systems.md) features before you enable them on your `/boot` file system.

## grub-reboot not resetting

GRUB seems to be unable to write to root Btrfs partitions [\[4\]](https://bbs.archlinux.org/viewtopic.php?id=166131). If you use grub-reboot to boot into another entry it will therefore be unable to update its on-disk environment. Either run grub-reboot from the other entry (for example when switching between various distributions) or consider a different file system. You can reset a "sticky" entry by executing `grub-editenv create` and setting `GRUB_DEFAULT=0` in your `/etc/default/grub` (do not forget `grub-mkconfig -o /boot/grub/grub.cfg`).

## Old Btrfs prevents installation

If a drive is formatted with Btrfs without creating a partition table (eg. /dev/sdx), then later has partition table written to, there are parts of the BTRFS format that persist. Most utilities and OS's do not see this, but GRUB will refuse to install, even with --force

```
# grub-install: warning: Attempting to install GRUB to a disk with multiple partition labels. This is not supported yet..
# grub-install: error: filesystem `btrfs' does not support blocklists.
```

You can zero the drive, but the easy solution that leaves your data alone is to erase the Btrfs superblock with `wipefs -o 0x10040 /dev/sdx`

## Windows 8/10 not found

A setting in Windows 8/10 called "Hiberboot", "Hybrid Boot" or "Fast Boot" can prevent the Windows partition from being mounted, so `grub-mkconfig` will not find a Windows install. Disabling Hiberboot in Windows will allow it to be added to the GRUB menu.

## GRUB rescue and encrypted /boot

When using an [encrypted /boot](configuration.md#encrypted-boot), and you fail to input a correct password, you will be dropped in grub-rescue prompt.

This grub-rescue prompt has limited capabilities. Use the following commands to complete the boot:

```
grub rescue> cryptomount <partition>
grub rescue> insmod normal
grub rescue> normal
```

See [this blog post](https://blog.stigok.com/2017/12/30/decrypt-and-mount-luks-disk-from-grub-rescue-mode.html) for a better description.

> **Note:** Before GRUB 2.12rc1, you had to manually create an EFI binary using `grub-mkimage` with a custom GRUB config file. For example, `/boot/grub/grub-pre.cfg`, with calls to `cryptomount`, `insmod normal`, and `normal`. This is no longer needed, `grub-install` is sufficient. However, you may have to run `grub-mkconfig -o /boot/grub/grub.cfg` at least once after upgrading from 2.06.

If you enter an invalid passphrase during boot and end up at the GRUB rescue shell, try `cryptomount -a` to mount all (hopefully only one) encrypted partitions or use `cryptomount -u $crypto_uuid` to mount a specific one. Then proceed with `insmod normal` and `normal` as usual.

If you enter a correct passphrase, but an `Invalid passphrase` error is immediately returned, make sure that the right cryptographic modules are specified. Use `cryptsetup luksDump /dev/nvme0n1p2` and check whether the hash function (SHA-256, SHA-512) matches the installed modules (`gcry_sha256`, `gcry_sha512`) and the PBKDF algorithm is `argon2id` or `pbkdf2`.

The hash and PBDKDF algorithms [can be changed](../Dm-crypt/Device_encryption.md#conversion-from-luks1-to-luks2-and-back) for existing keys, but you should not proceed without considering whether a backup is necessary.

## GRUB is installed but the menu is not shown at boot

Check `/etc/default/grub` if `GRUB_TIMEOUT` is set to `0`, in which case set it to a positive number: it sets the number of seconds before the default GRUB entry is loaded. Also check if `GRUB_TIMEOUT_STYLE` is set to `hidden` and set it to `menu`, so that the menu will be shown by default. Then [regenerate the main configuration file](configuration.md#generate-the-main-configuration-file) and reboot to check if it worked.

If it does not work, there may be incompatibility problems with the graphical terminal. Set `GRUB_TERMINAL_OUTPUT` to `console` in `/etc/default/grub` to disable the GRUB graphical terminal.

## GRUB is installed, but receive "ERROR CODE 1962 - No operating system found" message on older Lenovo machines

See [Fixing Lenovo’s ERROR CODE 1962 by spoofing the EFI boot entries](https://www.reddit.com/r/ManjaroLinux/comments/e682d6/fixing_lenovos_error_code_1962_by_spoofing_the/).
