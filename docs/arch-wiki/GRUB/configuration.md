---
title: "GRUB: Configuration"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/GRUB#Configuration"
license: "GFDL-1.3-or-later"
aliases: ["GRUB2", "Grub"]
categories: ["Boot loaders", "GNU"]
revision: 887250
updated: "2026-10-08"
part_of: "GRUB.md"
---

# GRUB: Configuration

On an installed system, GRUB loads the `/boot/grub/grub.cfg` configuration file each boot. You can follow [#Generated grub.cfg](configuration.md#generated-grubcfg) for using a tool, or [#Custom grub.cfg](configuration.md#custom-grubcfg) for a manual creation.

## Generated grub.cfg

This section only covers editing the `/etc/default/grub` configuration file. See [/Tips and tricks](Tips_and_tricks.md) for more information.

> **Note:** Remember to always [re-generate the main configuration file](configuration.md#generate-the-main-configuration-file) after making changes to `/etc/default/grub` and/or files in `/etc/grub.d/`.

> **Warning:** Update/reinstall the boot loader (see [#UEFI systems](uefi-systems.md) or [#BIOS systems](bios-systems.md)) if a new GRUB version changes the syntax of the configuration file: mismatching configuration can result in an unbootable system. For example, the new configuration might use a function unknown to the existing GRUB binary, causing unexpected behavior.

### Generate the main configuration file

After the installation, the main configuration file `/boot/grub/grub.cfg` needs to be generated. The generation process can be influenced by a variety of options in `/etc/default/grub` and scripts in `/etc/grub.d/`. For the list of options in `/etc/default/grub` and a concise description of each refer to GNU's [documentation](https://www.gnu.org/software/grub/manual/grub/html_node/Simple-configuration.html).

If you have not done additional configuration, the automatic generation will determine the root filesystem of the system to boot for the configuration file. For that to succeed, it is important that the system is either booted or [chrooted](../Chroot.md) into.

> **Note:**
> - The default file path is `/boot/grub/grub.cfg`, not `/boot/grub/i386-pc/grub.cfg`.
> - If you are trying to run *grub-mkconfig* in a [chroot](../Chroot.md) or [systemd-nspawn](../Systemd-nspawn.md) container, you might notice that it does not work: `grub-probe: error: failed to get canonical path of /dev/sdaX`. In this case, try using [arch-chroot](../Chroot.md#using-arch-chroot) as described in the [BBS post](https://bbs.archlinux.org/viewtopic.php?pid=1225067#p1225067).

Use the *grub-mkconfig* tool to generate `/boot/grub/grub.cfg`:

```
# grub-mkconfig -o /boot/grub/grub.cfg
```

By default the generation scripts automatically add menu entries for all installed Arch Linux [kernels](../Kernel.md) to the generated configuration.

> **Tip:**
> - After installing or removing a [kernel](../Kernel.md), you just need to re-run the above *grub-mkconfig* command.
> - For tips on managing multiple GRUB entries, for example when using both [linux](https://archlinux.org/packages/?name=linux) and [linux-lts](https://archlinux.org/packages/?name=linux-lts) kernels, see [/Tips and tricks#Multiple entries](Tips_and_tricks.md#multiple-entries).

To automatically add entries for other installed operating systems, see [#Detecting other operating systems](configuration.md#detecting-other-operating-systems).

You can add additional custom menu entries by editing `/etc/grub.d/40_custom` and re-generating `/boot/grub/grub.cfg`. Or you can create `/boot/grub/custom.cfg` and add them there. Changes to `/boot/grub/custom.cfg` do not require re-running *grub-mkconfig*, since `/etc/grub.d/41_custom` adds the necessary `source` statement to the generated configuration file.

> **Tip:** `/etc/grub.d/40_custom` can be used as a template to create `/etc/grub.d/nn_custom`, where `nn` defines the precedence, indicating the order the script is executed. The order scripts are executed determine the placement in the GRUB boot menu. `nn` should be greater than `06` to ensure necessary scripts are executed first.

See [#Boot menu entry examples](configuration.md#boot-menu-entry-examples) for custom menu entry examples.

### Detecting other operating systems

To have *grub-mkconfig* search for other installed systems and automatically add them to the menu, [install](../Help/Reading.md#installation-of-packages) the [os-prober](https://archlinux.org/packages/?name=os-prober) package and [mount](../File_systems.md#mount-a-file-system) the partitions from which the other systems boot. Then re-run *grub-mkconfig*. If you get the following output: `Warning: os-prober will not be executed to detect other bootable partitions` then edit `/etc/default/grub` and add/uncomment:

```
GRUB_DISABLE_OS_PROBER=false
```

Then try again.

> **Note:**
> - The exact mount point does not matter, *os-prober* reads the `mtab` to identify places to search for bootable entries.
> - Remember to mount the partitions each time you run *grub-mkconfig* in order to include the other operating systems every time.
> - *os-prober* might not work properly when run in a chroot. Try again after rebooting into the system if you experience this.

> **Tip:** You might also want GRUB to remember the last chosen boot entry, see [/Tips and tricks#Recall previous entry](Tips_and_tricks.md#recall-previous-entry).

#### Windows

For Windows installed in UEFI mode, make sure the [EFI system partition](../EFI_system_partition.md) containing the Windows Boot Manager (`bootmgfw.efi`) is mounted. Run `os-prober` as root to detect and generate an entry for it.

For Windows installed in BIOS mode, mount the Windows *system partition* (its [file system label](../Persistent_block_device_naming.md#by-label) should be `System Reserved` or `SYSTEM`). Run `os-prober` as root to detect and generate an entry for it.

> **Note:**
> - `os-prober` might try to `grub-mount` a partition to probe whether the requisite `.efi` file exists. You need to install [fuse3](https://archlinux.org/packages/?name=fuse3) to make `grub-mount` work properly. Otherwise, you may fail to detect a Windows system.
> - NTFS partitions may not always be detected when mounted with the default Linux drivers. If GRUB is not detecting it, try installing [NTFS-3G](../NTFS-3G.md) and remounting.

### Additional arguments

To pass custom additional arguments to the Linux image, you can set the `GRUB_CMDLINE_LINUX` + `GRUB_CMDLINE_LINUX_DEFAULT` variables in `/etc/default/grub`. The two are appended to each other and passed to kernel when generating regular boot entries. For the *recovery* boot entry, only `GRUB_CMDLINE_LINUX` is used in the generation.

It is not necessary to use both, but can be useful. For example, you could use `GRUB_CMDLINE_LINUX_DEFAULT="resume=UUID=uuid-of-swap-partition quiet"` where `uuid-of-swap-partition` is the [UUID](../Persistent_block_device_naming.md#by-uuid) of your swap partition to enable resume after [hibernation](../Power_management/Suspend_and_hibernate.md#hibernation). This would generate a recovery boot entry without the resume and without `quiet` suppressing kernel messages during a boot from that menu entry. Though, the other (regular) menu entries would have them as options.

By default *grub-mkconfig* determines the [UUID](../Persistent_block_device_naming.md#by-uuid) of the root filesystem for the configuration. To disable this, uncomment `GRUB_DISABLE_LINUX_UUID=true`.

For generating the GRUB recovery entry you have to ensure that `GRUB_DISABLE_RECOVERY` is not set to `true` in `/etc/default/grub`.

See [Kernel parameters](../Kernel_parameters.md) for more info.

### Setting the top-level menu entry

By default, *grub-mkconfig* sorts the included kernels using `sort -V` and uses the first kernel in that list as the top-level entry. This means that, for example, since `/boot/vmlinuz-linux-lts` is sorted before `/boot/vmlinuz-linux`, if you have both [linux-lts](https://archlinux.org/packages/?name=linux-lts) and [linux](https://archlinux.org/packages/?name=linux) installed, the LTS kernel will be the top-level menu entry, which may not be desirable. This can be overridden by specifying `GRUB_TOP_LEVEL="path_to_kernel"` in `/etc/default/grub`. For example, to make the regular kernel be the top-level menu entry, you can use `GRUB_TOP_LEVEL="/boot/vmlinuz-linux"`.

### LVM

> **This article or section is a candidate for merging with [#Installation](uefi-systems.md#installation).** **Notes:** grub-mkconfig is capable of detecting that it needs the `lvm` module, specifying it in `GRUB_PRELOAD_MODULES` is not required. Move warning to [#Installation](uefi-systems.md#installation) & [#Installation_2](../GRUB.md) or create a [Known issues section](https://wiki.archlinux.org/title/Help:Style#%22Known_issues%22_section) and document it there. (Discuss in [Talk:GRUB](https://wiki.archlinux.org/title/Talk:GRUB))

> **Warning:** GRUB does not support thin-provisioned logical volumes.

If you use [LVM](../LVM.md) for your `/boot` or `/` root partition, make sure that the `lvm` module is preloaded:

`/etc/default/grub`
```
GRUB_PRELOAD_MODULES="... lvm"
```

### RAID

> **This article or section is a candidate for merging with [#Installation](uefi-systems.md#installation).** **Notes:** grub-mkconfig is capable of detecting that it needs the `mdraid09` and/or `mdraid1x` modules, specifying them in `GRUB_PRELOAD_MODULES` is not required. Summarize the double grub-install in a note and move it to [#Installation](uefi-systems.md#installation); move `set root` stuff to [#Custom grub.cfg](configuration.md#custom-grubcfg). (Discuss in [Talk:GRUB](https://wiki.archlinux.org/title/Talk:GRUB))

GRUB provides convenient handling of [RAID](../RAID.md) volumes. You need to load GRUB modules `mdraid09` or `mdraid1x` to allow you to address the volume natively:

`/etc/default/grub`
```
GRUB_PRELOAD_MODULES="... mdraid09 mdraid1x"
```

For example, `/dev/md0` becomes:

```
set root=(md/0)
```

whereas a partitioned RAID volume (e.g. `/dev/md0p1`) becomes:

```
set root=(md/0,1)
```

To install grub when using RAID1 as the `/boot` partition (or using `/boot` housed on a RAID1 root partition), on BIOS systems, simply run *grub-install* on both of the drives, such as:

```
# grub-install --target=i386-pc --debug /dev/sda
# grub-install --target=i386-pc --debug /dev/sdb
```

Where the RAID 1 array housing `/boot` is housed on `/dev/sda` and `/dev/sdb`.

> **Note:** GRUB supports booting from [Btrfs](../Btrfs.md) RAID 0/1/10, but *not* RAID 5/6. You may use [mdadm](../RAID.md) for RAID 5/6, which is supported by GRUB.

### Encrypted /boot

GRUB also has special support for booting with an encrypted `/boot`. This is done by unlocking a [LUKS](../Dm-crypt.md) blockdevice in order to read its configuration and load any [initramfs](../Arch_boot_process.md#initramfs) and [kernel](../Kernel.md) from it. This option tries to solve the issue of having an [unencrypted boot partition](../Dm-crypt/Specialties.md#securing-the-unencrypted-boot-partition).

> **Tip:** `/boot` is **not** required to be kept in a separate partition; it may also stay under the system's root `/` directory tree.

To enable this feature encrypt the partition with `/boot` residing on it using [LUKS](../Dm-crypt.md) as normal. Then add the following option to `/etc/default/grub`:

`/etc/default/grub`
```
GRUB_ENABLE_CRYPTODISK=y
```

This option is used by grub-install to generate the grub `core.img`.

Make sure to [install grub](uefi-systems.md#installation) after modifying this option or encrypting the partition.

Without further changes you will be prompted twice for a passphrase: the first for GRUB to unlock the `/boot` mount point in early boot, the second to unlock the root filesystem itself as implemented by the initramfs. You can use a [keyfile](../Dm-crypt/Device_encryption.md#with-a-keyfile-embedded-in-the-initramfs) to avoid this.

> **Warning:**
> - If you want to [generate the main configuration file](configuration.md#generate-the-main-configuration-file), make sure that `/boot` is mounted.
> - In order to perform system updates involving the `/boot` mount point, ensure that the encrypted `/boot` is unlocked and mounted before performing an update. With a separate `/boot` partition, this may be accomplished automatically on boot by using [crypttab](../Dm-crypt/System_configuration.md#crypttab) with a [keyfile](../Dm-crypt/Device_encryption.md#with-a-keyfile-embedded-in-the-initramfs).

> **Note:**
> - If you use a special keymap, a default GRUB installation will not know it. This is relevant for how to enter the passphrase to unlock the LUKS blockdevice. See [/Tips and tricks#Manual configuration of core image for early boot](Tips_and_tricks.md#manual-configuration-of-core-image-for-early-boot).
> - If you experience issues getting the prompt for a password to display (errors regarding cryptouuid, cryptodisk, or "device not found"), try reinstalling GRUB and appending `--modules="part_gpt part_msdos"` to the end of your `grub-install` command.

> **Tip:** You can use [pacman hooks](https://bbs.archlinux.org/viewtopic.php?id=234607) to automount your `/boot` when upgrades need to access related files.

## Custom grub.cfg

> **This article or section needs expansion.** **Reason:** Add instructions on how to write a custom `/boot/grub/grub.cfg`. See [User:Eschwartz/Grub](https://wiki.archlinux.org/title/User:Eschwartz/Grub) for a proposed draft. (Discuss in [Talk:GRUB#Manually generate grub.cfg](https://wiki.archlinux.org/title/Talk:GRUB#Manually_generate_grub.cfg))

This section describes the manual creation of GRUB boot entries in `/boot/grub/grub.cfg` instead of relying on *grub-mkconfig*.

A basic GRUB config file uses the following options:

- `(hdX,Y)` is the partition *Y* on disk *X*, partition numbers starting at 1, disk numbers starting at 0
- `set default=N` is the default boot entry that is chosen after timeout for user action
- `set timeout=M` is the time *M* to wait in seconds for a user selection before default is booted
- `menuentry "title" {entry options}` is a boot entry titled `title`
- `set root=(hdX,Y)` sets the boot partition, where the kernel and GRUB modules are stored (boot need not be a separate partition, and may simply be a directory under the "root" partition (`/`))

### LoaderDevicePartUUID

For GRUB to set the `LoaderDevicePartUUID` UEFI variable required by [systemd-gpt-auto-generator(8)](https://man.archlinux.org/man/systemd-gpt-auto-generator.8) for [GPT partition automounting](../Systemd.md#gpt-partition-automounting), load the `bli` module in `grub.cfg`:

```
if [ "$grub_platform" = "efi" ]; then
  insmod bli
fi
```

### Boot menu entry examples

> **Tip:** These boot entries can also be used when using a `/boot/grub/grub.cfg` generated by *grub-mkconfig*. Add them to `/etc/grub.d/40_custom` and [re-generate the main configuration file](configuration.md#generate-the-main-configuration-file) or add them to `/boot/grub/custom.cfg`.

For tips on managing multiple GRUB entries, for example when using both [linux](https://archlinux.org/packages/?name=linux) and [linux-lts](https://archlinux.org/packages/?name=linux-lts) kernels, see [/Tips and tricks#Multiple entries](Tips_and_tricks.md#multiple-entries).

For [Archiso](https://wiki.archlinux.org/title/Archiso) and [Archboot](https://archboot.com) boot menu entries see [Multiboot USB drive#Boot entries](../Multiboot_USB_drive.md#boot-entries).

#### GRUB commands

##### "Shutdown" menu entry

```
menuentry "System shutdown" {
	echo "System shutting down..."
	halt
}
```

##### "Restart" menu entry

```
menuentry "System restart" {
	echo "System rebooting..."
	reboot
}
```

##### "UEFI Firmware Settings" menu entry

```
if [ ${grub_platform} == "efi" ]; then
	menuentry 'UEFI Firmware Settings' --id 'uefi-firmware' {
		fwsetup
	}
fi
```

#### EFI binaries

When launched in UEFI mode, GRUB can chainload other EFI binaries.

> **Tip:** To show these menu entries only when GRUB is launched in UEFI mode, enclose them in the following `if` statement:
> ```
> if [ ${grub_platform} == "efi" ]; then
> 	place UEFI-only menu entries here
> fi
> ```

##### UEFI Shell

You can launch [UEFI Shell](../Unified_Extensible_Firmware_Interface.md#uefi-shell) by placing it in the root of the [EFI system partition](../EFI_system_partition.md) and adding this menu entry:

```
menuentry "UEFI Shell" {
	insmod fat
	insmod chain
	search --no-floppy --set=root --file /shellx64.efi
	chainloader /shellx64.efi
}
```

##### gdisk

Download the [gdisk EFI application](../GPT_fdisk.md#gdisk-efi-application) and copy `gdisk_x64.efi` to `esp/EFI/tools/`.

```
menuentry "gdisk" {
	insmod fat
	insmod chain
	search --no-floppy --set=root --file /EFI/tools/gdisk_x64.efi
	chainloader /EFI/tools/gdisk_x64.efi
}
```

##### Chainloading a unified kernel image

If you have a [unified kernel image](../Unified_kernel_image.md) generated from following [Secure Boot](../Unified_Extensible_Firmware_Interface/Secure_Boot.md) or other means, you can add it to the boot menu. For example:

```
menuentry "Arch Linux" {
	insmod fat
	insmod chain
	search --no-floppy --set=root --fs-uuid FILESYSTEM_UUID
	chainloader /EFI/Linux/arch-linux.efi
}
```

#### Dual-booting

##### GNU/Linux

Assuming that the other distribution is on partition `sda2`:

```
menuentry "Other Linux" {
	set root=(hd0,2)
	linux /boot/vmlinuz (add other options here as required)
	initrd /boot/initramfs.img (if the other kernel uses/needs one)
}
```

Alternatively let GRUB search for the right partition by UUID or file system label:

```
menuentry "Other Linux" {
        # assuming that UUID is 763A-9CB6
	search --no-floppy --set=root --fs-uuid 763A-9CB6

        # search by label OTHER_LINUX (make sure that partition label is unambiguous)
        #search --no-floppy --set=root --label OTHER_LINUX

	linux /boot/vmlinuz (add other options here as required, for example: root=UUID=763A-9CB6)
	initrd /boot/initramfs.img (if the other kernel uses/needs one)
}
```

If the other distribution has already a valid `/boot` folder with installed GRUB, `grub.cfg`, kernel and initramfs, GRUB can be instructed to load these other `grub.cfg` files on-the-fly during boot. For example, for `hd0` and the fourth GPT partition:

```
menuentry "configfile hd0,gpt4"  {
        insmod part_gpt
        insmod btrfs
        insmod ext2
        set root='hd0,gpt4'
        configfile /boot/grub/grub.cfg
}
```

When choosing this entry, GRUB loads the `grub.cfg` file from the other volume and displays that menu. Any environment variable changes made by the commands in file will not be preserved after `configfile` returns. Press `Esc` to return to the first GRUB menu.

##### Windows installed in UEFI/GPT mode

This mode determines where the Windows boot loader resides and chain-loads it after GRUB when the menu entry is selected. The main task here is finding the EFI system partition and running the [boot loader](../Arch_boot_process.md#boot-loader) from it.

> **Note:** This menuentry will work only in UEFI boot mode and only if the Windows bitness matches the UEFI bitness. It will not work in BIOS installed GRUB. See [Dual boot with Windows#Windows UEFI vs BIOS limitations](../Dual_boot_with_Windows.md) and [Dual boot with Windows#Boot loader UEFI vs BIOS limitations](../Dual_boot_with_Windows.md) for more information.

```
if [ "${grub_platform}" == "efi" ]; then
	menuentry "Microsoft Windows Vista/7/8/8.1 UEFI/GPT" {
		insmod part_gpt
		insmod fat
		insmod chain
		search --no-floppy --fs-uuid --set=root $hints_string $fs_uuid
		chainloader /EFI/Microsoft/Boot/bootmgfw.efi
	}
fi
```

where `$hints_string` and `$fs_uuid` are obtained with the following two commands.

The `$fs_uuid` command determines the UUID of the EFI system partition:

`# grub-probe --target=fs_uuid esp/EFI/Microsoft/Boot/bootmgfw.efi`
```
1ce5-7f28
```

Alternatively one can run `lsblk --fs` and read the UUID of the EFI system partition from there.

The `$hints_string` command will determine the location of the EFI system partition, in this case harddrive 0:

`# grub-probe --target=hints_string esp/EFI/Microsoft/Boot/bootmgfw.efi`
```
--hint-bios=hd0,gpt1 --hint-efi=hd0,gpt1 --hint-baremetal=ahci0,gpt1
```

These two commands assume the ESP Windows uses is mounted at `esp`. There might be case differences in the path to Windows's EFI file, what with being Windows, and all.

##### Windows installed in BIOS/MBR mode

> **Note:** GRUB supports booting `bootmgr` directly and [chainloading](https://www.gnu.org/software/grub/manual/grub.html#Chain_002dloading) of partition boot sector is no longer required to boot Windows in a BIOS/MBR setup.

> **Warning:** It is the **system partition** that has `/bootmgr`, not your "real" Windows partition (usually `C:`). The system partition's [filesystem label](../Persistent_block_device_naming.md#by-label) is `System Reserved` or `SYSTEM` and the partition is only about 100 to 549 MiB in size. See [Wikipedia:System partition and boot partition](https://en.wikipedia.org/wiki/System_partition_and_boot_partition) for more information.

Throughout this section, it is assumed your Windows partition is `/dev/sda1`. A different partition will change every instance of `hd0,msdos1`.

> **Note:** These menu entries will work only in BIOS boot mode. It will not work in UEFI installed GRUB. See [Dual boot with Windows#Windows UEFI vs BIOS limitations](../Dual_boot_with_Windows.md) and [Dual boot with Windows#Boot loader UEFI vs BIOS limitations](../Dual_boot_with_Windows.md) .

In both examples `XXXX-XXXX` is the filesystem UUID which can be found with command `lsblk --fs`.

For Windows Vista/7/8/8.1/10:

```
if [ "${grub_platform}" == "pc" ]; then
	menuentry "Microsoft Windows Vista/7/8/8.1/10 BIOS/MBR" {
		insmod part_msdos
		insmod ntfs
		insmod ntldr
		search --no-floppy --fs-uuid --set=root --hint-bios=hd0,msdos1 --hint-efi=hd0,msdos1 --hint-baremetal=ahci0,msdos1 XXXX-XXXX
		ntldr /bootmgr
	}
fi
```

For Windows XP:

```
if [ "${grub_platform}" == "pc" ]; then
	menuentry "Microsoft Windows XP" {
		insmod part_msdos
		insmod ntfs
		insmod ntldr
		search --no-floppy --fs-uuid --set=root --hint-bios=hd0,msdos1 --hint-efi=hd0,msdos1 --hint-baremetal=ahci0,msdos1 XXXX-XXXX
		ntldr /ntldr
	}
fi
```

> **Note:** In some cases, GRUB may be installed without a clean Windows 8, in which case you cannot boot Windows without having an error with `\boot\bcd` (error code `0xc000000f`). You can fix it by going to Windows Recovery Console (`cmd.exe` from install disk) and executing:
> ```
> X:> bootrec.exe /fixboot
> X:> bootrec.exe /RebuildBcd
> ```
>
> Do **not** use `bootrec.exe /Fixmbr` because it will wipe GRUB out. Or you can use Boot Repair function in the Troubleshooting menu - it will not wipe out GRUB but will fix most errors. Also you would better keep plugged in both the target hard drive and your bootable device **ONLY**. Windows usually fails to repair boot information if any other devices are connected.

#### Using labels

It is possible to use file system labels, human-readable strings attached to file systems, by using the `--label` option to `search`. First of all, [make sure your file system has a label](../Persistent_block_device_naming.md#by-label).

Then, add an entry using labels. An example of this:

```
menuentry "Arch Linux, session texte" {
  search --label --set=root archroot
  linux /boot/vmlinuz-linux root=/dev/disk/by-label/archroot ro
  initrd /boot/initramfs-linux.img
}
```
