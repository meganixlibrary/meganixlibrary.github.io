---
title: "GRUB: UEFI systems"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/GRUB#UEFI_systems"
license: "GFDL-1.3-or-later"
aliases: ["GRUB2", "Grub"]
categories: ["Boot loaders", "GNU"]
revision: 887250
updated: "2026-10-08"
part_of: "GRUB.md"
---

# GRUB: UEFI systems

> **Note:**
> - It is recommended to read and understand the [Unified Extensible Firmware Interface](../Unified_Extensible_Firmware_Interface.md), [Partitioning#GUID Partition Table](../Partitioning.md#guid-partition-table) and [Arch boot process#UEFI 2](../Arch_boot_process.md#uefi-1) pages.
> - When installing to use UEFI it is important to boot the installation media in UEFI mode, otherwise *efibootmgr* will not be able to add the GRUB UEFI boot entry. Installing to the [fallback boot path](troubleshooting.md#defaultfallback-boot-path) will still work even in BIOS mode since it does not touch the NVRAM.
> - To boot from a disk using UEFI, an EFI system partition is required. Follow [EFI system partition#Check for an existing partition](../EFI_system_partition.md#check-for-an-existing-partition) to find out if you have one already, otherwise you need to create it.
> - This whole article assumes that inserting additional GRUB2 modules via `insmod` is possible. As discussed in [#Shim-lock](uefi-systems.md#shim-lock), this is not the case on UEFI systems with Secure Boot enabled. If you want to use any additional GRUB module that is not included in the standard GRUB EFI file `grubx64.efi` on a Secure Boot system, you have to re-generate the GRUB EFI `grubx64.efi` with `grub-mkstandalone` or reinstall GRUB using `grub-install` with the additional GRUB modules included.

## Installation

> **Note:**
> - UEFI firmwares are not implemented consistently across manufacturers. The procedure described below is intended to work on a wide range of UEFI systems but those experiencing problems despite applying this method are encouraged to share detailed information, and if possible the workarounds found, for their hardware-specific case. A [/EFI examples](EFI_examples.md) article has been provided for such cases.
> - The section assumes you are installing GRUB for x64 (64-bit) UEFI. For IA32 (32-bit) UEFI (not to be confused with 32-bit CPUs), replace `x86_64-efi` with `i386-efi` where appropriate. Follow the instructions in [Unified Extensible Firmware Interface#Checking the firmware bitness](../Unified_Extensible_Firmware_Interface.md#checking-the-firmware-bitness) to figure out your UEFI's bitness.

First, [install](../Help/Reading.md#installation-of-packages) the packages [grub](https://archlinux.org/packages/?name=grub) and [efibootmgr](https://archlinux.org/packages/?name=efibootmgr): *GRUB* is the boot loader while *efibootmgr* is used by the GRUB installation script to write boot entries to NVRAM.

Then follow the below steps to install GRUB to your disk:

1. [Mount the EFI system partition](../EFI_system_partition.md#mount-the-partition) and in the remainder of this section, substitute `esp` with its mount point.
2. Choose a boot loader identifier, here named `GRUB`. A directory of that name will be created in `esp/EFI/` to store the EFI binary and this is the name that will appear in the UEFI boot menu to identify the GRUB boot entry.
3. Execute the following command to install the GRUB EFI application `grubx64.efi` to `esp/EFI/GRUB/` and install its modules to `/boot/grub/x86_64-efi/`.
   > **Note:**
   > - Make sure to install the packages and run the `grub-install` command from the system in which GRUB will be installed as the boot loader. That means if you are booting from the live installation environment, you need to be inside the chroot when running `grub-install`. If for some reason it is necessary to run `grub-install` from outside of the installed system, append the `--boot-directory=` option with the path to the mounted `/boot` directory, e.g `--boot-directory=/mnt/boot`.
   > - Some motherboards cannot handle `bootloader-id` with spaces in it.
   > - EFI on [RAID](../RAID.md) mdadm 1 version / metadata 0.90 or 1.0 ONLY! So partitions start with a complete copy of the FAT filesystem then have mdadm label at the end. `grub-install` requires `--no-nvram` or else it errors with `efibootmgr: option requires an argument -- 'd'`. This is a [long open bug](https://savannah.gnu.org/bugs/?46805) ([Ubuntu discussion](https://bugs.launchpad.net/ubuntu/+source/grub-installer/+bug/1466150)). The fastest workaround is to manually add the entry for each partition in the array with [efibootmgr](../Unified_Extensible_Firmware_Interface.md#efibootmgr) ([Gentoo wiki goes a little more in depth on efibootmgr use](https://wiki.gentoo.org/wiki/Efibootmgr#Usage))
   ```
   # grub-install --target=x86_64-efi --efi-directory=esp --bootloader-id=GRUB
   ```

After the above installation completed, the main GRUB directory is located at `/boot/grub/`. Read [/Tips and tricks#Alternative install method](Tips_and_tricks.md#alternative-install-method) for how to specify an alternative location. Note that `grub-install` also tries to [create an entry in the firmware boot manager](troubleshooting.md#create-a-grub-entry-in-the-firmware-boot-manager), named `GRUB` in the above example – this will, however, fail if your boot entries are full or the systems prevents the boot order from being manipulated (e.g. Thinkpad [firmware](https://en.wikipedia.org/wiki/Firmware) has a setting called "Boot Order Lock" which needs to be disabled for efibootmgr to be able to add/remove entries); use [efibootmgr](../Unified_Extensible_Firmware_Interface.md#efibootmgr) to remove unnecessary entries.

> **Warning:** Remember to [#Generate the main configuration file](configuration.md#generate-the-main-configuration-file) after finalizing the configuration or else your os will not be in the grub menu.

> **Tip:** If you use the option `--removable` then GRUB will be installed to `esp/EFI/BOOT/BOOTX64.EFI` (or `esp/EFI/BOOT/BOOTIA32.EFI` for the `i386-efi` target) and you will have the additional ability of being able to boot from the drive in case EFI variables are reset or you move the drive to another computer. Usually you can do this by selecting the drive itself, similar to how you would using BIOS. If dual booting with Windows, be aware Windows usually places an EFI executable there, but its only purpose is to recreate the UEFI boot entry for Windows. If you are installing GRUB on a [Mac](../Mac.md), you will have to use this option. Some desktop motherboards will only look for an EFI executable in this location, making this option mandatory, in particular with MSI boards. If you execute a UEFI update, this update might delete the existing UEFI boot entries. Therefore, it is a potential fallback strategy to have the "removable" boot entry enabled.

> **Note:**
> - `--efi-directory` and `--bootloader-id` are specific to GRUB UEFI, `--efi-directory` replaces `--root-directory` which is deprecated.
> - You might note the absence of a *device_path* option (e.g.: `/dev/sda`) in the `grub-install` command. In fact any *device_path* provided will be ignored by the GRUB UEFI install script. Indeed, UEFI boot loaders do not use a MBR bootcode or partition boot sector at all.

See [UEFI troubleshooting](troubleshooting.md#uefi) in case of problems. Additionally see [/Tips and tricks#UEFI further reading](Tips_and_tricks.md#uefi-further-reading).

## Secure Boot support

GRUB fully supports secure boot utilising either CA keys or shim; the installation command, however, is different depending on which you intend to use.

> **Warning:**
> - Incorrectly configuring [Secure Boot](../Unified_Extensible_Firmware_Interface/Secure_Boot.md) can render your system unbootable. If for any reason you cannot boot after enabling secure boot then you should disable it in firmware and reboot the system.
> - Loading unnecessary modules in your [boot loader](../Arch_boot_process.md#boot-loader) has the potential to present a security risk, only use these commands if you need them.

### CA Keys

To make use of CA Keys the command is:

```
# grub-install --target=x86_64-efi --efi-directory=esp --bootloader-id=GRUB --modules="tpm" --disable-shim-lock
```

### Shim-lock

> **Note:** Before following this section you should make sure you have followed the instructions at [Secure Boot#shim](../Unified_Extensible_Firmware_Interface/Secure_Boot/implementing-secure-boot.md#shim) and have [sbsigntools](https://archlinux.org/packages/?name=sbsigntools) set-up and ready to receive keys.

When using Shim-lock, GRUB can only be successfully booted in Secure Boot mode if its EFI binary includes all of the modules necessary to read the filesystem containing the [vmlinuz](../Kernel.md) and [initramfs](../Arch_boot_process.md#initramfs) images.

Since GRUB version `2.06.r261.g2f4430cc0`, loading modules in Secure Boot Mode via `insmod` is no longer allowed, as this would violate the expectation to not sideload arbitrary code. If the GRUB modules are not embedded in the EFI binary, and GRUB tries to sideload/`insmod` them, GRUB will fail to boot with the message:

```
error: prohibited by secure boot policy
```

Ubuntu, according to [its official build script](https://git.launchpad.net/~ubuntu-core-dev/grub/+git/ubuntu/tree/debian/build-efi-images?h=debian/2.06-2ubuntu12), embeds the following GRUB modules in its signed GRUB EFI binary `grubx64.efi`:

- [the "basic" modules](https://git.launchpad.net/~ubuntu-core-dev/grub/+git/ubuntu/tree/debian/build-efi-images?h=debian/2.06-2ubuntu12#n87), necessary for booting from a CD or from a simple-partitioned disk: `all_video`, `boot`, `btrfs`, `cat`, `chain`, `configfile`, `echo`, `efifwsetup`, `efinet`, `ext2`, `fat`, `font`, `gettext`, `gfxmenu`, `gfxterm`, `gfxterm_background`, `gzio`, `halt`, `help`, `hfsplus`, `iso9660`, `jpeg`, `keystatus`, `loadenv`, `loopback`, `linux`, `ls`, `lsefi`, `lsefimmap`, `lsefisystab`, `lssal`, `memdisk`, `minicmd`, `normal`, `ntfs`, `part_apple`, `part_msdos`, `part_gpt`, `password_pbkdf2`, `png`, `probe`, `reboot`, `regexp`, `search`, `search_fs_uuid`, `search_fs_file`, `search_label`, `sleep`, `smbios`, `squash4`, `test`, `true`, `video`, `xfs`, `zfs`, `zfscrypt`, `zfsinfo`
- [the "platform-specific" modules](https://git.launchpad.net/~ubuntu-core-dev/grub/+git/ubuntu/tree/debian/build-efi-images?h=debian/2.06-2ubuntu12#n147) for x86_64-efi architecture, for example:
  - `play`: to play sounds during boot
  - `cpuid`: to the CPU at boot
  - `tpm`: to support Measured Boot / [Trusted Platform Modules](../Trusted_Platform_Module.md)
- [the "advanced" modules](https://git.launchpad.net/~ubuntu-core-dev/grub/+git/ubuntu/tree/debian/build-efi-images?h=debian/2.06-2ubuntu12#n159), consisting of modules:
  - `cryptodisk`: to boot from [plain-mode encrypted](../Dm-crypt.md) disks
  - `gcry_algorithm`: to support particular hashing and encryption algorithms
  - `luks`: to boot from [LUKS](../Dm-crypt.md)-encrypted disks:
  - `lvm`: to boot from [LVM](../LVM.md) logical volume disks
  - `mdraid09`, `mdraid1x`, `raid5rec`, `raid6rec`: to boot from [RAID](../RAID.md) virtual disks

You must construct your list of GRUB modules in the form of a shell variable that we denote as `GRUB_MODULES`. You can use the [latest Ubuntu script](https://git.launchpad.net/~ubuntu-core-dev/grub/+git/ubuntu/tree/debian/build-efi-images) as a starting point, and trim away modules that are not necessary on your system. Though you can completely omit the `--install-modules="${GRUB_MODULES}"` argument in the command below, doing so will include all the modules in your GRUB binary. Specifying a limited number of modules will make the boot process relatively faster, and save some space on the ESP partition.

You also need a [Secure Boot Advanced Targeting (SBAT)](https://github.com/rhboot/shim/blob/main/SBAT.md) file/section included in the EFI binary, to improve the security; if GRUB is launched from the UEFI shim loader. This SBAT file/section contains metadata about the GRUB binary (version, maintainer, developer, upstream URL) and makes it easier for shim to block certain GRUB versions from being loaded if they have security vulnerabilities[\[1\]](https://eclypsium.com/2020/07/29/theres-a-hole-in-the-boot/#additional)[\[2\]](https://wiki.ubuntu.com/SecurityTeam/KnowledgeBase/GRUB2SecureBootBypass2021), as explained in the [UEFI shim boot loader secure boot life-cycle improvements](https://github.com/rhboot/shim/blob/main/SBAT.md) document from shim.

The first-stage UEFI [boot loader](../Arch_boot_process.md#boot-loader) shim will fail to launch `grubx64.efi` if the SBAT section from `grubx64.efi` is missing!

If GRUB is installed, a sample SBAT *.csv* file is provided under `/usr/share/grub/sbat.csv`.

Reinstall GRUB using the provided `/usr/share/grub/sbat.csv` file and all the needed `GRUB_MODULES` and sign it:

```
# mkdir -p /boot/grub && grub-mkconfig -o /boot/grub/grub.cfg
# grub-mkstandalone --format=x86_64-efi --install-modules="${GRUB_MODULES}" --sbat /usr/share/grub/sbat.csv --output=esp/EFI/GRUB/grubx64.efi /boot/grub/grub.cfg
# sbsign --key MOK.key --cert MOK.crt --output esp/EFI/GRUB/grubx64.efi esp/EFI/GRUB/grubx64.efi
# cp esp/EFI/GRUB/grubx64.efi esp/EFI/BOOT/grubx64.efi
```

Reboot, select the key in *MokManager*, and Secure Boot should be working.

### Using Secure Boot

After installation see [Secure Boot#Implementing Secure Boot](../Unified_Extensible_Firmware_Interface/Secure_Boot/implementing-secure-boot.md) for instructions on enabling it.

If you are using the CA Keys method then key management, enrollment, and file signing can be automated by using [sbctl](https://archlinux.org/packages/?name=sbctl), see [Secure Boot#Assisted process with sbctl](../Unified_Extensible_Firmware_Interface/Secure_Boot/implementing-secure-boot.md#assisted-process-with-sbctl) for details.
