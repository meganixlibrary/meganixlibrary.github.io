---
title: "Arch boot process"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Arch_boot_process"
license: "GFDL-1.3-or-later"
aliases: ["Boot", "Boot process"]
categories: ["Boot process", "About Arch"]
revision: 885796
updated: "2026-09-17"
---

# Arch boot process

**Related articles**

- [Autostarting](Autostarting.md)
- [GUID Partition Table](Partitioning.md#guid-partition-table)
- [Master Boot Record](Partitioning.md#master-boot-record)
- [Unified Extensible Firmware Interface](Unified_Extensible_Firmware_Interface.md)
- [fstab](Fstab.md)
- [init](Init.md)
- [mkinitcpio](Mkinitcpio.md)
- [systemd](Systemd.md)

In order to boot Arch Linux, a Linux-capable [boot loader](Arch_boot_process.md#boot-loader) must be set up. The boot loader is responsible for loading the kernel and [initramfs](Arch_boot_process.md#initramfs) before initiating the boot process. The procedure is quite different for [BIOS](https://en.wikipedia.org/wiki/BIOS) and [UEFI](Unified_Extensible_Firmware_Interface.md) systems.

## Firmware types

The [firmware](https://en.wikipedia.org/wiki/Firmware) is the very first program that is executed once the system is switched on.

> **Tip:**
> - The words *BIOS* and *UEFI* are often used instead of *firmware*.
> - Do not confuse with [Linux firmware](Linux_firmware.md).

### UEFI

The [Unified Extensible Firmware Interface](Unified_Extensible_Firmware_Interface.md) has support for reading both the partition table as well as file systems. UEFI does not launch any [boot code from the Master Boot Record (MBR)](Partitioning.md#master-boot-record-bootstrap-code) whether it exists or not, instead booting relies on boot entries in the [NVRAM](https://en.wikipedia.org/wiki/Non-volatile_random-access_memory).

The UEFI specification mandates support for the [FAT12, FAT16, and FAT32](FAT.md) file systems (see [UEFI specification version 2.11, section 13.3.1.1](https://uefi.org/specs/UEFI/2.11/13_Protocols_Media_Access.html#file-system-format-1)), but any conformant vendor can optionally add support for additional file systems; for example, [HFS+](https://en.wikipedia.org/wiki/HFS%2B) or [APFS](https://en.wikipedia.org/wiki/APFS) in some Apple's firmwares. UEFI implementations also support [ISO 9660](https://en.wikipedia.org/wiki/ISO_9660) for optical discs.

UEFI launches EFI applications, e.g. [boot loaders](Arch_boot_process.md#boot-loader), boot managers, [UEFI shell](Unified_Extensible_Firmware_Interface.md#uefi-shell), etc. These applications are usually stored as files in the [EFI system partition](EFI_system_partition.md). Each vendor can store its files in the EFI system partition under the `/EFI/vendor_name` directory. The applications can be launched by adding a boot entry to the NVRAM or from the UEFI shell.

The UEFI specification has support for legacy [BIOS](Arch_boot_process.md#bios) booting with its [Compatibility Support Module (CSM)](https://en.wikipedia.org/wiki/Unified_Extensible_Firmware_Interface#CSM_booting). If CSM is enabled in the UEFI, the UEFI will generate CSM boot entries for all drives. If a CSM boot entry is chosen to be booted from, the UEFI's CSM will attempt to boot from the drive's MBR bootstrap code.

> **Note:** Intel is phasing out support for CSM, relying on the feature may not be feasible in the future.[\[1\]](https://www.intel.com/content/dam/support/us/en/documents/intel-nuc/Legacy-BIOS-Boot-Support-Removal-for-Intel-Platforms.pdf)

### BIOS

A [BIOS](https://en.wikipedia.org/wiki/BIOS) or Basic Input-Output System is in most cases stored in a flash memory in the motherboard itself and independent of the system storage. Originally created for the [IBM PC](https://en.wikipedia.org/wiki/IBM_PC) to handle hardware initialization and the boot process, it has been replaced progressively since 2010 by UEFI which does not suffer from the same technical limitations.

## System initialization

System switched on, the [power-on self-test](https://en.wikipedia.org/wiki/Power-on_self-test) (POST) is executed. See also [Modern CPUs have a backstage cast](https://www.devever.net/~hl/backstage-cast) by Hugo Landau.

### UEFI

1. After POST, UEFI initializes the hardware required for booting (disk, keyboard controllers etc.).
2. Firmware reads the boot entries in the NVRAM to determine which EFI application to launch and from where (e.g. from which disk and partition).
   - A boot entry could simply be a disk. In this case the firmware looks for an [EFI system partition](EFI_system_partition.md) on that disk and tries to find an EFI application in the fallback boot path `\EFI\BOOT\BOOTx64.EFI` (`BOOTIA32.EFI` on [systems with a IA32 (32-bit) UEFI](Unified_Extensible_Firmware_Interface.md#uefi-firmware-bitness)). This is how UEFI bootable removable media work.
3. Firmware launches the EFI application.
   - This could be a [boot loader](Arch_boot_process.md#boot-loader) or the Arch [kernel](Kernel.md) itself using an [EFI boot stub](EFI_boot_stub.md).
   - It could be some other EFI application such as the [UEFI shell](Unified_Extensible_Firmware_Interface.md#uefi-shell) or a [boot manager](Arch_boot_process.md#boot-loader) like [systemd-boot](Systemd-boot.md) or [rEFInd](REFInd.md).

If [Secure Boot](Unified_Extensible_Firmware_Interface/Secure_Boot.md) is enabled, the boot process will verify authenticity of the EFI binary by signature.

> **Note:** Some UEFI systems can only boot from the fallback boot path.

#### Multibooting

Since each OS or vendor can maintain its own files within the [EFI system partition](EFI_system_partition.md) without affecting the other, multi-booting using UEFI is just a matter of launching a different EFI application corresponding to the particular operating system's boot loader. This removes the need for relying on the [chain loading](https://en.wikipedia.org/wiki/Chain_loading) mechanisms of one [boot loader](Arch_boot_process.md#boot-loader) to load another OS.

See also [Dual boot with Windows](Dual_boot_with_Windows.md).

### BIOS

1. After POST, BIOS initializes the hardware required for booting (disk, keyboard controllers etc.).
2. BIOS launches the first 440 bytes ([the Master Boot Record bootstrap code area](Partitioning.md#master-boot-record-bootstrap-code)) of the first disk in the BIOS disk order.
3. The boot loader's first stage in the MBR boot code then launches its second stage code (if any) from either:
   - next disk sectors after the MBR, i.e. the so called post-MBR gap (only on a MBR partition table),
   - a partition or a partitionless disk [volume boot record](https://en.wikipedia.org/wiki/Volume_boot_record) (VBR),
   - for [GRUB](GRUB.md) on a GPT partitioned disk—a GRUB-specific [BIOS boot partition](GRUB/bios-systems.md#guid-partition-table-gpt-specific-instructions) (it is used in place of the post-MBR gap that does not exist in GPT).
4. The actual [boot loader](Arch_boot_process.md#boot-loader) is launched.
5. The boot loader then loads an operating system by either chain-loading or directly loading the operating system kernel.

## Boot loader

A [boot loader](https://en.wikipedia.org/wiki/Bootloader) is a piece of software started by the [firmware](https://en.wikipedia.org/wiki/Firmware)—[UEFI](Unified_Extensible_Firmware_Interface.md) or [BIOS](https://en.wikipedia.org/wiki/BIOS). It is responsible for loading the [kernel](Kernel.md) with the wanted [kernel parameters](Kernel_parameters.md) and any external [initramfs](Arch_boot_process.md#initramfs) images.

A [boot manager](https://www.rodsbooks.com/efi-bootloaders/principles.html) presents a menu of boot options, or provides some other way to control the boot process—i.e. it just runs other EFI executables.

In the case of UEFI, the kernel itself can be directly launched by the UEFI using the [EFI boot stub](EFI_boot_stub.md). A separate boot loader or a boot manager can still be used for the purpose of editing kernel parameters before booting.

Systems with [32-bit IA32 UEFI](Unified_Extensible_Firmware_Interface.md#uefi-firmware-bitness) require a boot loader that supports mixed mode booting.

> **Warning:** To successfully boot Arch, the boot loader needs access to the kernel and initramfs image(s) which typically reside in the `/boot` directory. That means the boot loader must have support for everything starting from the block devices, stacked block devices (LVM, RAID, dm-crypt, LUKS, etc.) and ending with the file system on which the kernel(s) and initramfs image(s) reside.
>
> Since almost no boot loader supports such stacked block devices and since file systems can introduce new features which may not yet be supported by any boot loader (e.g. [archlinux/packaging/packages/grub#7](https://gitlab.archlinux.org/archlinux/packaging/packages/grub/-/issues/7), [FS#79857](https://bugs.archlinux.org/task/79857), [FS#59047](https://bugs.archlinux.org/task/59047), [FS#58137](https://bugs.archlinux.org/task/58137), [FS#51879](https://bugs.archlinux.org/task/51879), [FS#46856](https://bugs.archlinux.org/task/46856), [FS#38750](https://bugs.archlinux.org/task/38750), [FS#21733](https://bugs.archlinux.org/task/21733) and [fscrypt](Fscrypt.md) encrypted directories), using a separate [/boot partition](Partitioning.md#boot) with a universally supported file system, such as [FAT32](FAT.md), is oftentimes more feasible.

### Feature comparison

> **Note:**
> - As GPT is part of the UEFI specification, all UEFI boot loaders support GPT disks. GPT on BIOS systems is possible, using either "hybrid booting" with [Hybrid MBR](https://www.rodsbooks.com/gdisk/hybrid.html), or the new [GPT-only](https://repo.or.cz/syslinux.git/blob/HEAD:/doc/gpt.txt) protocol. This protocol may however cause issues with certain BIOS implementations; see [rodsbooks](https://www.rodsbooks.com/gdisk/bios.html#bios) for details.
> - As [Secure Boot](Unified_Extensible_Firmware_Interface/Secure_Boot.md) is part of the UEFI specification, all UEFI boot loaders support it, although some have limitations.

| Name | Firmware | Firmware | [Partition table](Partitioning.md#partition-table) | [Partition table](Partitioning.md#partition-table) | Multi-boot | [File systems](File_systems.md) | Notes |
|---|---|---|---|---|---|---|---|
| **Name** | **BIOS** | **[UEFI](Unified_Extensible_Firmware_Interface.md)** | **[MBR](Partitioning.md#master-boot-record)** | **[GPT](Partitioning.md#guid-partition-table)** | **Multi-boot** | **[File systems](File_systems.md)** | **Notes** |
| **[Clover](Clover.md)** | Yes | Yes | No | Yes | Yes | [Extensible](Clover.md#supported-file-systems)^2,5 | Can emulate UEFI on legacy BIOS systems. |
| **[EFI boot stub](EFI_boot_stub.md)** | – | Yes¹ | Yes | Yes | – | Inherited from firmware² | The kernel is a valid EFI executable which can be directly launched from UEFI or from another UEFI boot loader. |
| **[GRUB](GRUB.md)** | Yes | Yes³ | Yes | Yes | Yes | [Built-in](GRUB/supported-file-systems.md) | Supports RAID, LUKS and LVM (but not thin provisioned volumes). See [GRUB](GRUB.md) for setup-specific limitations. |
| **[Limine](Limine.md)** | Yes | Yes³ | Yes | Yes | Yes | [Limited](Limine.md#supported-file-systems) |  |
| **[rEFInd](REFInd.md)** | No | Yes | Yes | Yes | Yes⁴ | [Extensible](REFInd.md#supported-file-systems)^2,5 | Supports auto-detecting kernels and parameters without explicit configuration, and supports fastboot [\[2\]](https://bbs.archlinux.org/viewtopic.php?id=258805). |
| **[Syslinux](Syslinux.md)** | Yes | [Partial](Syslinux.md#limitations-of-uefi-syslinux)¹ | Yes | Yes | [Partial](Syslinux.md#chainloading) | [Limited](Syslinux.md#supported-file-systems) | No support for certain file system features.<br>Can only access the file system it was [installed to](Syslinux.md#chainloading). |
| **[systemd-boot](Systemd-boot.md)** | No | Yes³ | [Manual](https://github.com/systemd/systemd/issues/1125) | Yes | Yes⁴ | [Extensible](Systemd-boot.md#supported-file-systems)^2,5 | Can only launch binaries from the [ESP](EFI_system_partition.md) it is installed to or from the Extended Boot Loader Partition (XBOOTLDR partition) on the same disk.<br>Automatically detects [unified kernel images](Unified_kernel_image.md) placed in `esp/EFI/Linux/`. |
| **[Unified kernel image](Unified_kernel_image.md)** | – | Yes³ | Yes | Yes | – | Inherited from firmware² | [systemd-stub(7)](https://man.archlinux.org/man/systemd-stub.7), a kernel, initramfs and kernel command line packed into EFI executable to be loaded directly from UEFI firmware or another boot loader. |
| **[GRUB Legacy](GRUB_Legacy.md)** | Yes | No | Yes | No | Yes | [Limited](GRUB_Legacy.md#supported-file-systems) | [Discontinued](https://www.gnu.org/software/grub/grub-legacy.html) in favor of [GRUB](GRUB.md). |
| **[LILO](LILO.md)** | Yes | No | Yes | [Partial](https://salsa.debian.org/joowie-guest/upstream_lilo/-/commit/29a64e6b92cac22d472f4b352de5b1535e4afc5f) | Yes | [Limited](LILO.md#supported-file-systems) | [Discontinued](https://web.archive.org/web/20180323163248/http://lilo.alioth.debian.org/) due to limitations (e.g. with Btrfs, GPT, RAID, encryption). |

1. While the binary can be signed for [Secure Boot](Unified_Extensible_Firmware_Interface/Secure_Boot.md), it does no following verification, thus breaking the chain of trust.
2. File system support is inherited from the firmware. The UEFI specification mandates support for the FAT12, FAT16 and FAT32 file systems[\[3\]](https://uefi.org/specs/UEFI/2.11/13_Protocols_Media_Access.html#file-system-format-1), but vendors can optionally add support for additional file systems; for example, the firmware in Apple [Macs](Mac.md) supports the HFS+ file system. If the firmware provides an interface for loading [UEFI drivers](Unified_Extensible_Firmware_Interface.md#uefi-drivers) on startup, then support for additional file systems can be added by loading (independently acquired) file system drivers.
3. Supports mixed mode booting. I.e. it can boot a 64-bit x86_64 Linux kernel on [32-bit IA32 UEFI](Unified_Extensible_Firmware_Interface.md#uefi-firmware-bitness).
4. A [boot manager](https://www.rodsbooks.com/efi-bootloaders/principles.html). It can only launch other EFI applications, for example, Linux kernel images built with `CONFIG_EFI_STUB=y` and [Windows Boot Manager](https://learn.microsoft.com/en-us/windows-hardware/drivers/bringup/boot-and-uefi#understanding-the-windows-boot-manager) (`bootmgfw.efi`).
5. Supports loading [UEFI file system drivers](Unified_Extensible_Firmware_Interface.md#uefi-drivers).

See also [Wikipedia:Comparison of boot loaders](https://en.wikipedia.org/wiki/Comparison_of_boot_loaders).

## Kernel

The [boot loader](Arch_boot_process.md#boot-loader) boots the [vmlinux image](https://en.wikipedia.org/wiki/vmlinux) containing the [kernel](Kernel.md).

The kernel functions on a low level (*kernelspace*) interacting between the hardware of the machine and the programs. The kernel initially performs hardware enumeration and initialization before continuing to userspace. See [Wikipedia:Kernel (operating system)](https://en.wikipedia.org/wiki/Kernel_%28operating_system%29) and [Wikipedia:Linux kernel](https://en.wikipedia.org/wiki/Linux_kernel) for a detailed explanation.

## initramfs

An *initramfs* (***init***ial ***RAM*** ***f***ile ***s***ystem) image is a [cpio](https://en.wikipedia.org/wiki/cpio) archive providing the necessary files for *early userspace* (see below) to successfully start the late userspace. This predominantly means all kernel modules, user space tools, associated libraries, supporting files like udev rules, etc. required to locate, access and mount the root file system. With the concept of initramfs it is possible to handle even more complex setups, like booting from an external drive, stacked devices (logical volumes, software RAIDs, compression, encryption) or running a tiny SSH server in early userspace for remote unlocking or maintenance tasks of the root file system.

The majority of modules will be loaded during later stages of the init process by [udev](Udev.md) after having switched root to the root file system.

The process is as follows:

1. The root file system at `/` starts out as an empty [rootfs](https://docs.kernel.org/filesystems/ramfs-rootfs-initramfs.html), which is a special instance of tmpfs or ramfs. This is the temporary root file system where the initramfs images will be unpacked to.
2. The kernel unpacks its builtin initramfs into the temporary root. Arch Linux's [officially supported kernels](Kernel.md#officially-supported-kernels) use an empty archive for the builtin initramfs, which is the default when building Linux.
3. The kernel unpacks external initramfs images in the order they are specified by the command line passed by the [boot loader](Arch_boot_process.md#boot-loader), overwriting any files from the embedded initramfs or previously unpacked files. Note that multiple initramfs images can be combined in a single file and the kernel will process them in their order in the file.
   - If the first initramfs image is uncompressed, after unpacking it, the kernel will look for CPU [microcode](Microcode.md) updates and ACPI table updates in `/kernel/x86/microcode/` and `/kernel/firmware/acpi/`, respectively.
   - After processing the CPU microcode and ACPI table updates, the kernel will proceed to unpack the rest of the initramfs images, if any.

Initramfs images are Arch's preferred method for setting up the early userspace and can be generated with [mkinitcpio](Mkinitcpio.md), [dracut](Dracut.md) or [booster](Booster.md).

### Running without initramfs

> **Note:** It is generally discouraged to run without initramfs. This setup is fragile and may require extra troubleshooting.

It is possible for the kernel to boot from a disk partition directly. Although lack of initramfs imposes significant amount of restrictions.

Restrictions of the [officially supported kernels](Kernel.md#officially-supported-kernels):

- Only [Btrfs](Btrfs.md) and [Ext4](Ext4.md) file system drivers are built-in, other file systems can not be used for root partition.
- Only [virtio](Device_file.md#virtio-blk) and [SCSI/SATA/AHCI](Device_file.md#scsi) drivers are built-in, other storage kinds ([NVMe](Solid_state_drive/NVMe.md), [USB](USB_storage_devices.md), [device mapper](https://en.wikipedia.org/wiki/Device_mapper) etc.) can not be used for root partition.

Generic restrictions:

- [GPT partition automounting](Systemd.md#gpt-partition-automounting) can not be used, the `root` [kernel parameter](Kernel_parameters.md) is always required.
- [Persistent block device naming](Persistent_block_device_naming.md) for `root` is restricted to `PARTUUID` and `PARTLABEL` [\[4\]](https://github.com/torvalds/linux/blob/v7.2/block/early-lookup.c#L216-L243).
- [Mount](File_systems.md#mount-a-file-system) options for `rootflags` are limited (e.g. `noatime` does not work [\[5\]](https://bugzilla.kernel.org/show_bug.cgi?id=61601)), but desired options can be applied on later boot stages via [fstab](Fstab.md). In such case make initial mount read-only (`rootflags=ro`) to avoid possible side effects.
- [systemd-gpt-auto-generator(8)](https://man.archlinux.org/man/systemd-gpt-auto-generator.8) can not be used and [causes issues](https://github.com/systemd/systemd/issues/16953). Disable it by setting the `systemd.gpt_auto=no` kernel parameter.
- [LVM](LVM.md) or encryption can not be used for root volume.
- [Btrfs multi-device file system](Btrfs/file-system-creation.md#multi-device-file-system) can not be used for root volume.
- [Early microcode loading](Microcode.md#early-loading) is not possible. A "lightweight" solution could be [microcode in separate initramfs files](Microcode.md#microcode-in-a-separate-initramfs-file).

If no initramfs image is provided, the kernel always contains still an empty image to start from [\[6\]](https://docs.kernel.org/filesystems/ramfs-rootfs-initramfs.html#populating-initramfs). So there should be no issues with root partition [pinning](https://github.com/torvalds/linux/blob/1b907d0507354b74a4f2c286380cd6059af79248/fs/namespace.c#L4222).

## Early userspace

The *early userspace* stage, a.k.a. the *initramfs stage*, takes place in rootfs consisting of the files provided by the [#initramfs](Arch_boot_process.md#initramfs). Early userspace starts by the kernel executing the `/init` binary as PID 1.

The function of early userspace is [configurable](Mkinitcpio.md#hook-list), but its main purpose is to bootstrap the system to the point where it can access the root file system. This includes:

- [systemd-modules-load(8)](https://man.archlinux.org/man/systemd-modules-load.8) loads kernel modules, such as any block device modules needed to mount the real root file system.
- Set up the storage stack where the root file system may be lying on, e.g. through [dm-crypt](Dm-crypt.md), [dm-verity](Dm-verity.md), [mdadm](RAID.md), [LVM](LVM.md), [systemd-repart](Systemd-repart.md), etc.
  - Handle decryption of the real root file system, if applicable.
- Resolve the [persistent block device names](Persistent_block_device_naming.md) to real device through [udev](Udev.md).
- Load the DRM module, as [early KMS](Kernel_mode_setting.md#early-kms-start) is enabled by default.

Note that the early userspace serves more than just setting up the root file system. There are tasks that can only be performed before the root file system is mounted, such as [fsck](Fsck.md) and resuming from [hibernation](Power_management/Suspend_and_hibernate.md#hibernation).

At the final stage of early userspace, the real root is mounted at `/sysroot/` and then switched to by using `systemctl switch-root` when using systemd-based initramfs or [switch_root(8)](https://man.archlinux.org/man/switch_root.8) when using busybox-based initramfs. The late userspace starts by executing the [init](Init.md) program from the real root file system.

## Late userspace

The startup of late userspace is executed by the [init](Init.md) process. Arch officially uses [systemd](Systemd.md) which is built on the concept of units and services, but the functionality described here largely overlaps with other init systems.

### getty

The init process calls [getty](Getty.md) once for each [virtual terminal](https://en.wikipedia.org/wiki/Virtual_console) (typically six of them). *getty* initializes each terminal and protects it from unauthorized access. When the username and password are provided, *getty* checks them against `/etc/passwd` and `/etc/shadow`, then calls [login(1)](https://man.archlinux.org/man/login.1).

#### Login

The *login* program begins a session for the user by setting environment variables and starting the user's shell, based on `/etc/passwd`. The *login* program displays the contents of [/etc/motd](https://en.wikipedia.org/wiki/motd_%28Unix%29) (*m*essage *o*f *t*he *d*ay) after a successful login, just before it executes the login shell. It is a good place to display your Terms of Service to remind users of your local policies or anything you wish to tell them.

#### Shell

Once the user's [shell](Command-line_shell.md) is started, it will typically run a [runtime configuration file](Command-line_shell.md#configuration-files), such as [bashrc](Bash.md#configuration-files), before presenting a prompt to the user. If the account is configured to [start X at login](Xinit.md#autostart-x-at-login), the runtime configuration file will call [startx](Xinit.md) or [xinit](Xinit.md). Jump to [#Graphical session (Xorg)](Arch_boot_process.md#graphical-session-xorg) for the end.

### Display manager

> **This article or section needs expansion.** **Reason:** This section only describes the process with [Xorg](Xorg.md) but does not explain what happens with [Wayland](Wayland.md). (Discuss in [Talk:Arch boot process](https://wiki.archlinux.org/title/Talk:Arch_boot_process))

Additionally, [init](Init.md) can be configured to start a [display manager](Display_manager.md) instead of *getty* on a specific virtual terminal. This requires manually [enabling](Help/Reading.md#control-of-systemd-units) its [systemd service file](Systemd.md#using-units). The display manager then starts a graphical session.

#### Graphical session (Xorg)

[xinit](Xinit.md) runs the user's [xinitrc](Xinit.md#xinitrc) runtime configuration file, which normally starts a [window manager](Window_manager.md) or a [desktop environment](Desktop_environment.md). When the user is finished and exits, *xinit*, *startx*, the shell, and login will terminate in that order, returning to *getty* or the display manager.

## See also

- [Wikipedia:Booting process of Linux](https://en.wikipedia.org/wiki/Booting_process_of_Linux)
- [Inside the Linux boot process](https://web.archive.org/web/20230313210814/https://developer.ibm.com/articles/l-linuxboot/)
- [Rod Smith - Managing EFI Boot Loaders for Linux](https://www.rodsbooks.com/efi-bootloaders/)
- [NeoSmart: The BIOS/MBR Boot Process](https://neosmart.net/wiki/mbr-boot-process/)
- [Lennart Poettering - Linux Boot Partitions and How to Set Them Up](https://0pointer.net/blog/linux-boot-partitions.html)
- [Wikipedia:initramfs](https://en.wikipedia.org/wiki/initramfs)
- [Early Userspace in Arch Linux](https://web.archive.org/web/20150430223035/http://archlinux.me/brain0/2010/02/13/early-userspace-in-arch-linux/)
- [Kernel Newbie Corner: initrd and initramfs](https://www.linux.com/learn/kernel-newbie-corner-initrd-and-initramfs-whats)
- [bootup(7)](https://man.archlinux.org/man/bootup.7) (mostly about the systemd initramfs userspace portion)
