---
title: "mkinitcpio"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Mkinitcpio"
license: "GFDL-1.3-or-later"
categories: ["Initramfs", "Kernel", "Arch projects", "Commands"]
revision: 886405
updated: "2026-09-28"
---

# mkinitcpio

**Related articles**

- [/Minimal initramfs](Mkinitcpio/Minimal_initramfs.md)
- [Booster](Booster.md)
- [Boot debugging](General_troubleshooting.md#boot-problems)
- [Kernel modules](Kernel_module.md)
- [Unified kernel image](Unified_kernel_image.md)
- [dracut](Dracut.md)

[mkinitcpio](https://gitlab.archlinux.org/archlinux/mkinitcpio/mkinitcpio) is a [Bash](Bash.md) script used to create [initramfs](Arch_boot_process.md#initramfs) (initial RAM file system) images. There are two distinct approaches how the various tasks during initial ramdisk phase are performed:

- **systemd-based initramfs (the default)**

  [systemd](Systemd.md) is already started at the beginning of the initial ramdisk phase. The tasks to be executed are determined by regular systemd unit files. See [systemd bootup process](https://www.freedesktop.org/software/systemd/man/latest/bootup.html).

  **Pros**:
  - Tightly integrated with the rest of the systemd ecosystem, leading to a more consistent and streamlined boot process.
  - Parallelize certain boot tasks more effectively, potentially leading to faster overall boot times in some scenarios.
  - More comprehensive set of features like [systemd-cryptsetup-generator](Dm-crypt/System_configuration.md#using-systemd-cryptsetup-generator) or [GPT partition automounting](Systemd.md#gpt-partition-automounting).

  **Cons**:
  - More dependencies and larger size: Generally results in a larger initramfs due to the inclusion of systemd binaries and its dependencies. This can slightly increase boot time.

- **Busybox-based initramfs**

  An init script is started that in turn scans the filesystem of the initial ramdisk for scripts to be executed (here in this context called runtime hooks).

  **Pros**:
  - Lightweight and smaller in size, fewer dependencies.
  - The init script and runtime hooks are executed sequentially, making it easier to identify which step caused problems during boot.

  **Cons**:
  - Uses [busybox ash](https://en.wikipedia.org/wiki/Almquist_shell#Embedded_Linux) scripts during the boot process, providing none of the advantages of the systemd-based initramfs.

The concrete variant is determined by the presence or absence of the `systemd` hook in the `HOOKS` array of `/etc/mkinitcpio.conf`. See [#Hook list](Mkinitcpio.md#hook-list) for more details.

## Installation

The [mkinitcpio](https://archlinux.org/packages/?name=mkinitcpio) package is a dependency of the [kernel](Kernel.md#officially-supported-kernels) packages, so most users will already have it [installed](Help/Reading.md#installation-of-packages).

## Image creation and activation

### Automated generation

Every time a kernel is installed or upgraded, a [pacman hook](https://wiki.archlinux.org/title/Pacman#Hooks) automatically generates a *.preset* file for the kernel in `/etc/mkinitcpio.d/` if one does not already exist. For example `linux.preset` for the official stable [linux](https://archlinux.org/packages/?name=linux) kernel package. A preset is simply a list of information required to create initial ramdisk images, instead of manually specifying the various parameters and the location of the output files. By default, it contains the instructions to create only the first image, the second one must be [explicitly enabled](Mkinitcpio.md#fallback-initramfs-generation):

1. The *default* ramdisk image created following the directives specified in the [configuration](Mkinitcpio.md#configuration).
2. The *fallback* ramdisk image, same as above except that the *autodetect* hook is skipped during creation, thus including a full range of modules which supports most systems.

After creating the preset, the pacman hook calls the *mkinitcpio* script which generates the image(s), using the information provided in the preset.

> **Note:** *.preset* files are used to automatically regenerate the initramfs after a kernel update; be careful when editing them.

### Manual generation

To run the script manually, refer to the [mkinitcpio(8)](https://man.archlinux.org/man/mkinitcpio.8) manual page for instructions. In particular, to (re-)generate an initramfs image based on the preset provided by a kernel package, use the `-p`/`--preset` option followed by the preset to utilize. For example, for the [linux](https://archlinux.org/packages/?name=linux) package, use the command:

```
# mkinitcpio -p linux
```

To (re-)generate initramfs images based on all existing presets, use the `-P`/`--allpresets` switch. This is typically used to regenerate all the initramfs images after a change of the global [configuration](Mkinitcpio.md#configuration):

```
# mkinitcpio -P
```

Users may create any number of initramfs images with a variety of different configurations. The desired image must be specified in the respective [boot loader](Arch_boot_process.md#boot-loader) configuration file.

### Customized generation

Users can generate an image using an alternative configuration file. For example, the following will generate an initial ramdisk image according to the directions in `/etc/mkinitcpio-custom.conf` and save it as `/boot/initramfs-custom.img`.

```
# mkinitcpio --config /etc/mkinitcpio-custom.conf --generate /boot/initramfs-custom.img
```

If generating an image for a kernel other than the one currently running, add the kernel release version to the command line. The installed kernel releases can be found in `/usr/lib/modules/`, the syntax is consistent with the output of the command `uname -r` for each kernel.

```
# mkinitcpio --generate /boot/initramfs-custom2.img --kernel 5.7.12-arch1-1
```

### Unified kernel images

*mkinitcpio* can create [unified kernel images](Unified_kernel_image.md) (UKIs) either by itself or via [systemd-ukify](https://archlinux.org/packages/?name=systemd-ukify). If [systemd-ukify](https://archlinux.org/packages/?name=systemd-ukify) is absent or explicitly disabled using `--no-ukify`, the UKI will be assembled by mkinitcpio itself. Advanced features of *ukify* will not be available then.

See [unified kernel image](Unified_kernel_image.md) for details about UKI generation.

## Configuration

The primary configuration file for *mkinitcpio* is `/etc/mkinitcpio.conf`. Drop-in configuration files are also supported, e.g. `/etc/mkinitcpio.conf.d/myhooks.conf` (they aren't taken into account if mkinitcpio is called with `-c`/`--config` option and/or use a preset containing `ALL_config`). Additionally, preset definitions are provided by kernel packages in the `/etc/mkinitcpio.d` directory (e.g. `/etc/mkinitcpio.d/linux.preset`).

Users can modify seven variables within the configuration file, see [mkinitcpio.conf(5) § VARIABLES](https://man.archlinux.org/man/mkinitcpio.conf.5#VARIABLES) for more details:

- **`MODULES`**: Kernel modules to be loaded before any boot hooks are run.
- **`BINARIES`**: Additional binaries to be included in the initramfs image.
- **`FILES`**: Additional files to be included in the initramfs image.
- **`HOOKS`**: Hooks are scripts that execute in the initial ramdisk.
- **`COMPRESSION`**: Used to compress the initramfs image.
- **`COMPRESSION_OPTIONS`**: Extra arguments to pass to the `COMPRESSION` program. Usage of this setting is strongly discouraged. *mkinitcpio* will handle special requirements for compressors (e.g. passing `--check=crc32` to xz), and misusage can easily lead to an unbootable system.
- **`MODULES_DECOMPRESS`**: Whether to decompress loadable kernel modules and firmware files or to keep them in their original compressed form.

> **Note:**
> - Some hooks that may be required for your system like **lvm2**, **mdadm_udev**, and **encrypt** are **NOT** enabled by default. Read the [#HOOKS](Mkinitcpio.md#hooks) section carefully for instructions.
> - Preset files created by *mkinitcpio* before Version 36 set the variable `ALL_config`, which prevents drop-in configuration files from being loaded. To enable drop-in files, comment out the line `ALL_config="/etc/mkinitcpio.conf"` in older preset files.

### MODULES

The `MODULES` array is used to specify modules to load before anything else is done.

Modules suffixed with a `?` will not throw errors if they are not found. This might be useful for custom kernels that compile in modules which are listed explicitly in a hook or configuration file.

> **Note:**
> - If using out-of-tree file systems that will be mounted in early userspace (e.g. when using such a file system as the root file system), their modules (e.g. `zfs`) **must** be added to the `MODULES` array.
> - If using the **encrypt** or **sd-encrypt** hook, the keyboard modules and/or filesystems needed to unlock the LUKS device during system boot need to be added to the `MODULES` array when the target system differs from the one used to run *mkinitcpio*. For example, if you use a keyfile on an ext2 file system but no ext2 file system is mounted at the time *mkinitcpio* runs, add `ext2`. See [dm-crypt/System configuration#cryptkey](Dm-crypt/System_configuration.md#cryptkey) for more details.
> - If using a keyboard through a USB 3 hub and wish to use it to unlock a LUKS device, add `xhci_hcd`. Some laptops need `i2c_hid_acpi` module for the built-in keyboard.
> - If using displays connected to a docking station, you might need to add a module for your graphics card to make initrd output visible (e.g. `i915` for most Intel cards).

### BINARIES and FILES

These options allow users to add files to the image. Both `BINARIES` and `FILES` are added before hooks are run, and may be used to override files used or provided by a hook. `BINARIES` are auto-located within a standard `PATH` and are dependency-parsed, meaning any required libraries will also be added. `FILES` are added *as-is*. For example:

```
FILES=(/usr/lib/firmware/edid/vrr.bin)
```

```
BINARIES=(kexec)
```

Note that as both `BINARIES` and `FILES` are [Bash](Bash.md) arrays, multiple entries can be added delimited with spaces.

### HOOKS

The `HOOKS` array is the most important setting in the file. Hooks are small scripts describing what will be added to the initramfs image. Some hooks are accompanied by a so-called runtime hook providing startup functionality, such as starting a daemon, or assembling a stacked block device.

Hooks are referred to by their name, and executed in the order they are listed in the `HOOKS` array of the configuration file. The recommended order of the [hook list](Mkinitcpio.md#hook-list) should be followed unless you know what you are doing.

The default `HOOKS` setting should be sufficient for most simple, single disk setups. For root filesystems based on stacked devices or spanning multiple devices such as [LVM](LVM.md), [RAID](RAID.md), or [dm-crypt](Dm-crypt.md), see the respective wiki pages for further necessary configuration.

#### Build hooks

Build hooks (aka install hooks) are shell script files sourced by the bash shell during execution of *mkinitcpio* and usually contain two functions: `build` and `help`. The `build` function describes the modules, binaries and other files to be added to the initramfs image. An API, documented by [mkinitcpio(8)](https://man.archlinux.org/man/mkinitcpio.8), serves to facilitate the addition of these items. The `help` function outputs a short description about functionality and usage of the hook.

For a list of all available hooks:

```
$ mkinitcpio -L
```

Use *mkinitcpio'*s `-H`/`--hookhelp` option to output help for a specific hook, for example:

```
$ mkinitcpio -H udev
```

Build hooks are located in `/usr/lib/initcpio/install/`, custom build hooks can be placed in `/etc/initcpio/install/`.

#### Runtime hooks

Each build hook listed in the `HOOKS` array may be accompanied by zero or one runtime hook of the same name. Runtime hooks are shell scripts sourced by the busybox `ash` shell during initramfs phase. They are responsible for startup tasks such as starting a daemon, or assembling a stacked block device. A build hook installs the corresponding runtime hook by calling `add_runscript`. Runtime hooks may contain several functions:

`run_earlyhook`: Functions of this name will be run once the API file systems have been mounted and the kernel command line has been parsed. This is generally where additional daemons, such as udev, which are needed for the early boot process are started from.

`run_hook`: Functions of this name are run shortly after the early hooks. This is the most common hook point, and operations such as assembly of stacked block devices should take place here.

`run_latehook`: Functions of this name are run after the root device has been mounted. This should be used, sparingly, for further setup of the root device, or for mounting other file systems, such as `/usr`.

`run_cleanuphook`: Functions of this name are run as late as possible, and in the reverse order of how they are listed in the `HOOKS` array in the configuration file. These hooks should be used for any last minute cleanup, such as shutting down any daemons started by an early hook.

With the exception of `run_cleanuphook`, these functions are executed in the order the corresponding build hooks are listed in the `HOOKS` array. Runtime hooks are located in `/usr/lib/initcpio/hooks/`, custom runtime hooks can be placed in `/etc/initcpio/hooks/`.

> **Note:** Runtime hooks are only used by a busybox initramfs. A systemd based initramfs (`systemd` present in the `HOOKS` array) does not run any runtime hooks, but uses systemd units instead.

#### Post hooks

Post hooks are shell scripts or executables run after an image has been (re)generated in order to perform additional tasks like signing.

To each executable the following arguments are passed in this order:

1. the **kernel** used (may be empty in some circumstances);
2. the generated **initramfs image**;
3. (optional) the generated **unified kernel image**.

Additionally, the following environment variables are set:

`KERNELVERSION` the full kernel version.

`KERNELDESTINATION` the default location where the kernel should be located on order to be booted.

Post hooks are located in `/usr/lib/initcpio/post/` (hooks provided by packages) and `/etc/initcpio/post/` (custom hooks).

#### Hook list

A table of hooks and how they affect image creation and runtime follows.

> **This article or section needs expansion.** **Reason:** Add info about `hostdata`, `memdisk`, `sleep` and `strip`, find out if `dmraid`, etc. work/are needed for systemd based initramfs. (Discuss in [Talk:Mkinitcpio#Improvements for the Common hooks table and section about systemd hook](https://wiki.archlinux.org/title/Talk:Mkinitcpio#Improvements_for_the_Common_hooks_table_and_section_about_systemd_hook))

| systemd init | busybox init | [Build hook](Mkinitcpio.md#build-hooks) | [Runtime hook](Mkinitcpio.md#runtime-hooks) (busybox init only) |
|---|---|---|---|
| *optional* | **base** | Sets up all initial directories and installs base utilities and libraries. Always keep this hook as the first hook unless you know what you are doing, as it provides critical busybox init when not using **systemd** hook.<br>Optional when using the **systemd** hook as it only provides a busybox recovery shell. In addition to enabling **base**, you'll need to add `SYSTEMD_SULOGIN_FORCE=1` to your [kernel parameters](Kernel_parameters.md) to use the shell. | – |
| **systemd** | **udev** | Adds udevd, udevadm, and a small subset of udev rules to your image. | Starts the udev daemon and processes uevents from the kernel; creating device nodes. As it simplifies the boot process by not requiring the user to explicitly specify necessary modules, using it is recommended. |
| **systemd** | **usr** | Adds support for `/usr` on a separate partition. See [#/usr as a separate partition](Mkinitcpio.md#usr-as-a-separate-partition) for details. | Mounts the `/usr` partition after the real root has been mounted. |
| **systemd** | **resume** | Adds `lzo` and `lz4` kernel modules to allow resuming when using a hibernation image compression algorithm other than the compile-time default. Adds the [systemd-hibernate-resume(8)](https://man.archlinux.org/man/systemd-hibernate-resume.8) binary to support resuming from a hibernation image specified via the `HibernateLocation` UEFI variable. | Tries to resume from the "suspend to disk" state. See [Hibernation](Power_management/Suspend_and_hibernate.md#hibernation) for further configuration. |
| – | **btrfs** | Sets the required modules to enable [Btrfs](Btrfs.md) for using multiple devices with Btrfs. You need to have [btrfs-progs](https://archlinux.org/packages/?name=btrfs-progs) installed to use this. This hook is not required for using Btrfs on a single device where the `filesystems` hook suffices. | Runs `btrfs device scan` to assemble a multi-device Btrfs root file system when **udev** hook or **systemd** hook is not present. The [btrfs-progs](https://archlinux.org/packages/?name=btrfs-progs) package is required for this hook. |
| **autodetect** |  | Shrinks your initramfs to a smaller size by creating a whitelist of modules from a scan of sysfs. Be sure to verify included modules are correct and none are missing. This hook must be run before other subsystem hooks in order to take advantage of auto-detection. Any hooks placed before 'autodetect' will be installed in full. | – |
| **microcode** |  | Prepends an uncompressed initramfs image with early [microcode](Microcode.md) update files for Intel and AMD processors. Uses microcode files from `/usr/lib/firmware/amd-ucode/` and `/usr/lib/firmware/intel-ucode/` if they are available or extracts `/boot/amd-ucode.img` and `/boot/intel-ucode.img` otherwise.<br>If the **autodetect** hook runs before this hook, it will only add early microcode update files for the processor of the system the image is built on.<br>The use of this hook replaces the now deprecated `--microcode` flag, and the `microcode` option in the preset files. This also allows you to drop the microcode `initrd` lines from your boot configuration as they are now packed together with the main initramfs image. | – |
| **modconf** |  | Includes modprobe configuration files from `/etc/modprobe.d/` and `/usr/lib/modprobe.d/`. | – |
| **kms** |  | Adds GPU modules to provide [early KMS start](Kernel_mode_setting.md#configuration). Additionally adds modules that are required by privacy screens built into the LCD panel of some laptops. | – |
| **keyboard** |  | Adds the necessary modules for keyboard devices. Use this if you have a USB or serial keyboard and need it in early userspace (either for entering encryption passphrases or for use in an interactive shell). As a side effect, modules for some non-keyboard input devices might be added too, but this should not be relied on.<br>> **Note:** For systems that are booted with different hardware configurations (e.g. laptops with external keyboard vs. internal keyboard or [headless systems](https://en.wikipedia.org/wiki/Headless_computer)), this hook needs to be placed before **autodetect** in order to be able to use the keyboard at boot time, for example to unlock an encrypted device when using the `encrypt` hook. | – |
| **sd-vconsole** | **keymap** | Adds the specified [console keymap(s)](Linux_console/Keyboard_configuration.md#persistent-configuration) from `/etc/vconsole.conf` to the initramfs. If you use [system encryption](Dm-crypt/Encrypting_an_entire_system.md), especially full-disk encryption, make sure you add it before the `encrypt` hook. | Loads the specified console keymap(s) from `/etc/vconsole.conf` during early userspace. |
| **sd-vconsole** | **consolefont** | Adds the specified [console font](Linux_console.md#persistent-configuration) from `/etc/vconsole.conf` to the initramfs. | Loads the specified console font from `/etc/vconsole.conf` during early userspace. |
| **block** |  | Adds block device modules. If the **autodetect** hook runs before this hook, it will only add modules for block devices used on the system. Exceptions are the `ahci`, `sd_mod`, `usb_storage`, `uas`, `mmc_block`, `nvme`, `virtio_scsi` and `virtio_blk` modules which will always be added unconditionally. | – |
| *not implemented* | **net** | Adds the necessary modules for a network device. You must have [mkinitcpio-nfs-utils](https://archlinux.org/packages/?name=mkinitcpio-nfs-utils) installed to use this, see [#Using net](Mkinitcpio.md#using-net) for details. | Provides handling for an NFS-based root file system. |
| *?* | **dmraid** | Provides support for fakeRAID root devices. You must have [dmraid](https://archlinux.org/packages/?name=dmraid) installed to use this. Note that it is preferred to use [mdadm](RAID.md) with the **mdadm_udev** hook with fakeRAID if your controller supports it. See [#Using RAID](Mkinitcpio.md#using-raid) for details. | Locates and assembles fakeRAID block devices using `dmraid`. |
| **mdadm_udev** |  | Provides support for assembling RAID arrays via udev. You must have [mdadm](https://archlinux.org/packages/?name=mdadm) installed to use this. See [RAID#Configure mkinitcpio](RAID.md#configure-mkinitcpio) for details. | – |
| **sd-encrypt** | **encrypt** | Adds the `dm_crypt` kernel module and the `cryptsetup` tool to the image. You must have [cryptsetup](https://archlinux.org/packages/?name=cryptsetup) installed to use this.<br>> **Note:** Take notice of the remarks for the *keyboard* hook above to unlock an encrypted device during boot, and/or the filesystem remarks in [#MODULES](Mkinitcpio.md#modules) when you use a file to unlock. | Detects and unlocks an encrypted root partition. See [#Runtime customization](Mkinitcpio.md#runtime-customization) for further configuration.<br>For **sd-encrypt** see [dm-crypt/System configuration#Using systemd-cryptsetup-generator](Dm-crypt/System_configuration.md#using-systemd-cryptsetup-generator). |
| **sd-encrypt-opensc** | – | Extends the *sd-encrypt* hook to support unlocking LUKS volumes using [PKCS#11 tokens or smartcards](Systemd-cryptenroll.md#pkcs11-tokens-or-smartcards). | – |
| **lvm2** |  | Adds the device mapper kernel module and the `lvm` tool to the image. You must have [lvm2](https://archlinux.org/packages/?name=lvm2) installed to use this. This is necessary if you have your root file system on [LVM](LVM.md). | – |
| **filesystems** |  | This includes necessary file system modules into your image. This hook is **required** unless you specify your file system modules in `MODULES`. | – |
| **fsck** |  | Adds the fsck binary and file system-specific helpers to allow running fsck against your root device (and `/usr` if separate) prior to mounting. If added after the **autodetect** hook, only the helper specific to your root file system will be added. Usage of this hook is **strongly** recommended, and it is required with a separate `/usr` partition. It is highly recommended that if you include this hook that you also include any necessary modules to ensure your keyboard will work in early userspace.<br>The use of this hook requires the `rw` parameter to be set on the [kernel command line](Kernel_parameters.md) ([discussion](https://bbs.archlinux.org/viewtopic.php?pid=1307895#p1307895)). See [fsck#Boot time checking](Fsck.md#boot-time-checking) for more details. | – |
| **acpi_override** |  | Adds ACPI Machine Language (*.aml*) files found in `/usr/lib/initcpio/acpi_override/` and `/etc/initcpio/acpi_override/` to the early uncompressed initramfs image so that the kernel can override ACPI tables (e.g. [DSDT](DSDT.md)) very early during boot.[\[1\]](https://docs.kernel.org/admin-guide/acpi/initrd_table_override.html) | – |

> **Note:** This table is not complete, as packages can provide custom hooks.

### COMPRESSION

The kernel supports several formats for compression of the initramfs: [gzip](https://archlinux.org/packages/?name=gzip), [bzip2](https://archlinux.org/packages/?name=bzip2), lzma ([xz](https://archlinux.org/packages/?name=xz)), [xz](https://archlinux.org/packages/?name=xz), lzo ([lzop](https://archlinux.org/packages/?name=lzop)), [lz4](https://archlinux.org/packages/?name=lz4) and [zstd](https://archlinux.org/packages/?name=zstd). By default mkinitcpio uses zstd compression for kernel version 5.9 and newer and gzip for kernel versions older than 5.9.

The provided `mkinitcpio.conf` has the various `COMPRESSION` options commented out. Uncomment one if you wish to switch to another compression method and make sure you have the corresponding compression utility installed. If none is specified, the default method is used. If you wish to create an uncompressed image, specify `COMPRESSION=cat` in the configuration file or use `-z cat` on the command line.

> **Tip:**
> - lz4 and xz compression utilities are multithreaded by default and zstd is run in multithreaded mode (with the `-T0` option which tries to spawn as many threads as detected cores).
> - With a compression ratio typically around 2.5 on the image in its high compression mode (`-9`), lz4 achieves the fastest decompression speed. For a slightly better compression, lzo is still fast to decompress. zstd offers a versatile solution, with multi-threaded compression and a wide range of compression levels through its options — see [zstd(1) § Operation Modifiers](https://man.archlinux.org/man/zstd.1#Operation_Modifiers). xz achieves the smallest size with a reduction factor around 5 in its high compression preset (`-9`), at the cost of a much slower decompression speed.

### COMPRESSION_OPTIONS

These are additional flags passed to the program specified by `COMPRESSION`, such as:

```
COMPRESSION_OPTIONS=(-9)
```

This option can be left empty; *mkinitcpio* will ensure that any supported compression method has the necessary flags to produce a working image.

> **Warning:** Misuse of this option may lead to an **unbootable system** if the kernel is unable to unpack the resultant archive.

With the default zstd compression, to save space for custom kernels (especially with a [dual boot](Dual_boot_with_Windows.md) setup when using the EFI system partition as `/boot`), the `--long` option is very effective. However, systems with limited RAM may not be able to decompress initramfs using this option. The `-v` option may also be desired to see details during the initramfs generation. For example:

```
COMPRESSION="zstd"
COMPRESSION_OPTIONS=(-v -5 --long)
```

Highest, but slowest, compression can be achieved by using xz with the `-9e` compression level and also decompressing the loadable kernel modules and firmware:

```
COMPRESSION="xz"
COMPRESSION_OPTIONS=(-9e)
MODULES_DECOMPRESS="yes"
```

### MODULES_DECOMPRESS

`MODULES_DECOMPRESS` controls whether the kernel module and firmware files are decompressed during initramfs creation. The default value is `no`.

Arch compresses its [kernel](Kernel.md) modules and [linux-firmware](https://archlinux.org/packages/?name=linux-firmware) with zstd at level 19. When using a higher compression than that for the initramfs, setting `MODULES_DECOMPRESS="yes"` will allow to reduce the initramfs size even further. This comes at the expense of increased RAM and CPU usage at early boot which negatively affects systems with limited RAM or weak CPUs since the kernel will spend more time to decompress the whole initramfs image than it would take to decompress the individual modules and firmware upon loading them.

> **Tip:** Near the end of the initramfs generation process, all remaining *.bz2*, *.gz*, *.lz4*, *.lzma*, *.lzo*, *.xz* and *.zst* files are moved to the early uncompressed initramfs image to avoid double compression.

## Runtime customization

> **This article or section needs expansion.** **Reason:** Which options work with the `systemd` hook and which are `base`-only? (Discuss in [Talk:Mkinitcpio](https://wiki.archlinux.org/title/Talk:Mkinitcpio))

Runtime configuration options can be passed to `init` and certain hooks via the kernel command line. Kernel command-line parameters are often supplied by the boot loader. The options discussed below can be appended to the kernel command line to alter default behavior. See [Kernel parameters](Kernel_parameters.md) and [Arch boot process](Arch_boot_process.md) for more information.

### init from base hook

- **`root=`**: This is the most important parameter specified on the kernel command line, as it determines what device will be mounted as your proper root device. *mkinitcpio* is flexible enough to allow a wide variety of formats; see [Persistent block device naming#Kernel parameters](Persistent_block_device_naming.md#kernel-parameters) for examples.

> **Note:** The following boot parameters alter the default behavior of `init` in the initramfs environment. See `/usr/lib/initcpio/init` for details. They will not work when `systemd` hook is being used since the `init` from `base` hook is replaced.

- **`break`**: If `break` or `break=premount` is specified, `init` pauses the boot process (after loading hooks, but before mounting the root file system) and launches an interactive shell which can be used for troubleshooting purposes. This shell can be launched after the root has been mounted by specifying `break=postmount`. Normal boot continues after exiting from the shell.

- **`disablehooks=`**

  Disable hooks at runtime by adding `disablehooks=hook1[,hook2,...]`. For example:
  ```
  disablehooks=resume
  ```

- **`earlymodules=`**: Alter the order in which modules are loaded by specifying modules to load early via `earlymodules=mod1[,mod2,...]`. (This may be used, for example, to ensure the correct ordering of multiple network interfaces.)

See [Boot debugging](General_troubleshooting.md#boot-problems) and [mkinitcpio(8)](https://man.archlinux.org/man/mkinitcpio.8) for other parameters.

### Using RAID

See [RAID#Configure mkinitcpio](RAID.md#configure-mkinitcpio).

### Using net

> **Note:** NFSv4 is not yet supported [FS#28287](https://bugs.archlinux.org/task/28287).

**Required packages**

`net` requires the [mkinitcpio-nfs-utils](https://archlinux.org/packages/?name=mkinitcpio-nfs-utils) package.

**Kernel parameters**

Comprehensive and up-to-date information can be found in the official [kernel documentation](https://docs.kernel.org/admin-guide/nfs/nfsroot.html).

**ip=**

This parameter tells the kernel how to configure IP addresses of devices and also how to set up the IP routing table. It can take up to nine arguments separated by colons: `ip=<client-ip>:<server-ip>:<gw-ip>:<netmask>:<hostname>:<device>:<autoconf>:<dns0-ip>:<dns1-ip>:<ntp0-ip>`.

If this parameter is missing from the kernel command line, all fields are assumed to be empty, and the defaults mentioned in the [kernel documentation](https://docs.kernel.org/admin-guide/nfs/nfsroot.html) apply. In general this means that the kernel tries to configure everything using autoconfiguration.

The `<autoconf>` parameter can appear alone as the value to the `ip` parameter (without all the `:` characters before). If the value is `ip=off` or `ip=none`, no autoconfiguration will take place, otherwise autoconfiguration will take place. The most common way to use this is `ip=dhcp`.

For parameters explanation, see the [kernel documentation](https://docs.kernel.org/admin-guide/nfs/nfsroot.html).

Examples:

```
ip=127.0.0.1:::::lo:none  --> Enable the loopback interface.
ip=192.168.1.1:::::eth2:none --> Enable static eth2 interface.
ip=:::::eth0:dhcp --> Enable dhcp protocol for eth0 configuration.
```

> **Note:** Make sure to use kernel device names (e.g. `eth0`) for the `<device>` parameter, the persistent names (e.g. `enp2s0`) will not work. See [Network configuration#Network interfaces](Network_configuration.md#network-interfaces) for details.

**BOOTIF=**

If you have multiple network cards, this parameter can include the MAC address of the interface you are booting from. This is often useful as interface numbering may change, or in conjunction with pxelinux IPAPPEND 2 or IPAPPEND 3 option. If not given, `eth0` will be used.

Example:

```
BOOTIF=01-A1-B2-C3-D4-E5-F6  # Note the prepended "01-" and capital letters.
```

**nfsroot=**

If the `nfsroot` parameter is NOT given on the command line, the default `/tftpboot/%s` will be used.

```
nfsroot=[<server-ip>:]<root-dir>[,<nfs-options>]
```

Run `mkinitcpio -H net` for parameter explanation.

### Using LVM

If your root device is on [LVM](LVM.md), see [Install Arch Linux on LVM#Adding mkinitcpio hooks](https://wiki.archlinux.org/title/Install_Arch_Linux_on_LVM#Adding_mkinitcpio_hooks).

### Using encrypted root

If using an [encrypted root](Dm-crypt/Encrypting_an_entire_system.md) see [dm-crypt/System configuration#mkinitcpio](Dm-crypt/System_configuration.md#mkinitcpio) for detailed information on which hooks to include.

### /usr as a separate partition

If you keep `/usr` as a separate partition, you must adhere to the following requirements:

- Add the `fsck` hook, mark `/usr` with a `passno` of `2` in `/etc/fstab` to run the check on the partition at startup. While recommended for everyone, it is mandatory if you want your `/usr` partition to be fsck'ed at boot-up. Without this hook, `/usr` will never be fsck'd.
- If not using the systemd hook, add the `usr` hook. This will mount the `/usr` partition after root is mounted.

## Tips and tricks

### Fallback initramfs generation

[Fallback](Mkinitcpio.md#automated-generation) initramfs generation is disabled by default. To enable it:

- Adjust the respective **.preset** files in `/etc/mkinitcpio.d/`
  - Disable `PRESETS=('default')` and enable `PRESETS=('default' 'fallback')` instead
  - Enable `fallback_image="/boot/initramfs-linux-fallback.img"`
  - Enable `fallback_options="--skiphooks autodetect"`
- Regenerate initramfs
- Update your [boot loader](Arch_boot_process.md#boot-loader) configuration.

> **Note:** The lack of a fallback initramfs can deprive you of another option to boot into the system in case a default initramfs fails. Make sure you have a bootable [installation medium](USB_flash_installation_medium.md) for rescue purposes on hand.

## Troubleshooting

### Extracting the image

If you are curious about what is inside the initramfs image, you can extract it and poke at the files inside of it.

The initramfs image is an SVR4 CPIO archive, generated via the *find* and *bsdcpio* commands, optionally compressed with a compression scheme understood by the kernel. For more information on the compression schemes, see [#COMPRESSION](Mkinitcpio.md#compression).

The [mkinitcpio](https://archlinux.org/packages/?name=mkinitcpio) package includes a utility called [lsinitcpio(1)](https://man.archlinux.org/man/lsinitcpio.1) which will list and/or extract the contents of initramfs images.

You can list the files in the image with:

```
# lsinitcpio /boot/initramfs-linux.img
```

And to extract them all in the current directory:

```
# lsinitcpio --extract /boot/initramfs-linux.img
```

You can also get a human-friendly listing of the important parts of the image (kernel version, early CPIO presence, included modules and binaries, etc.):

```
# lsinitcpio --analyze /boot/initramfs-linux.img
```

### Recompressing a modified extracted image

Invoke the `build_image` function of the `/usr/bin/mkinitcpio` script with parameters

```
build_image outfile compression
```

It can be done by creating a new script with the contents of the `build_image` function and running it with the above parameters. This will compress the contents present in the current directory in a file named `outfile`.

> **Warning:** It is a good idea to rename the automatically generated `/boot/initramfs-linux.img` before you overwrite it, so you can easily undo your changes. Be prepared for making a mistake that prevents your system from booting. If this happens, you will need to boot through the fallback, or a boot CD, to restore your original, run *mkinitcpio* to overwrite your changes, or fix them yourself and recompress the image.

### "/dev must be mounted" when it already is

The test used by *mkinitcpio* to determine if `/dev` is mounted is to see if `/dev/fd/` is there. If everything else looks fine, it can be "created" manually by:

```
# ln -s /proc/self/fd /dev/
```

(Obviously, `/proc` must be mounted as well. *mkinitcpio* requires that anyway, and that is the next thing it will check.)

### Possibly missing firmware for module XXXX

When initramfs are being rebuilt after a kernel update, you might get warnings:

```
==> WARNING: Possibly missing firmware for module: 'module_name'
```

If these messages appear when generating a *default* initramfs image, then, as the warning says, installing additional firmware may be required. Most common firmware files can be acquired by [installing](Help/Reading.md#installation-of-packages) the [linux-firmware](https://archlinux.org/packages/?name=linux-firmware) package. For other packages providing firmware see the table below or try searching for the module name in the [official repositories](https://wiki.archlinux.org/title/Official_repositories) or [AUR](https://wiki.archlinux.org/title/Arch_User_Repository).

Otherwise, if the messages only appear when generating the *fallback* initramfs image you have the following options:

- You can safely ignore the warnings, if you know that you do not use the affected hardware.
- If you want to suppress the warnings, you can install the missing firmware. The meta-package [mkinitcpio-firmware](https://aur.archlinux.org/packages/mkinitcpio-firmware/) (AUR) contains most optional firmwares. Alternatively, manually install the needed packages:
  | Module | Package |
  |---|---|
  | aic94xx | [aic94xx-firmware](https://aur.archlinux.org/packages/aic94xx-firmware/) (AUR) |
  | ast | [ast-firmware](https://aur.archlinux.org/packages/ast-firmware/) (AUR) |
  | bfa | [linux-firmware-qlogic](https://archlinux.org/packages/?name=linux-firmware-qlogic) |
  | bnx2x | [linux-firmware-broadcom](https://archlinux.org/packages/?name=linux-firmware-broadcom) |
  | liquidio | [linux-firmware-liquidio](https://archlinux.org/packages/?name=linux-firmware-liquidio) |
  | mlxsw_spectrum | [linux-firmware-mellanox](https://archlinux.org/packages/?name=linux-firmware-mellanox) |
  | nfp | [linux-firmware-nfp](https://archlinux.org/packages/?name=linux-firmware-nfp) |
  | qat_420xx | [linux-firmware-intel](https://archlinux.org/packages/?name=linux-firmware-intel) |
  | qed | [linux-firmware-qlogic](https://archlinux.org/packages/?name=linux-firmware-qlogic) |
  | qla1280 | [linux-firmware-qlogic](https://archlinux.org/packages/?name=linux-firmware-qlogic) |
  | qla2xxx | [linux-firmware-qlogic](https://archlinux.org/packages/?name=linux-firmware-qlogic) |
  | wd719x | [wd719x-firmware](https://aur.archlinux.org/packages/wd719x-firmware/) (AUR) |
  | xhci_pci<br>xhci_pci_renesas | [upd72020x-fw](https://aur.archlinux.org/packages/upd72020x-fw/) (AUR) |

- If you want to get rid of the warnings, but do not want to waste your system space on unneeded firmware packages, you can disable [fallback initramfs generation](Mkinitcpio.md#fallback-initramfs-generation) altogether.

For unavailable firmware, you can suppress the warnings by creating dummy files, e.g.:

```
# echo 'Silence the "Possibly missing firmware for module" message' \
    | tee /usr/lib/firmware/qat_6xxx{,_mmp}.bin >/dev/null
```

### No PS/2 controller found

On some motherboards (mostly ancient ones, but also a few new ones), the i8042 controller cannot be automatically detected. It is rare, but some people will surely be without keyboard. You can detect this situation in advance. If you have a PS/2 port and get `i8042: PNP: No PS/2 controller found. Probing ports directly` message, add `atkbd` to the `MODULES` array.[\[2\]](https://archlinux.org/news/linux-313-warning-ps2-keyboard-support-is-now-modular/)

### Boot succeeds on one machine and fails on another

*mkinitcpio'*s `autodetect` hook filters unneeded [kernel modules](Kernel_module.md) in the primary initramfs scanning `/sys` and the modules loaded at the time it is run. If you transfer your `/boot` directory to another machine and the boot sequence fails during early userspace, it may be because the new hardware is not detected due to missing kernel modules. Note that USB 2.0 and 3.0 need different kernel modules.

To fix, first try choosing the [fallback](Mkinitcpio.md#image-creation-and-activation) image from your [boot loader](Arch_boot_process.md#boot-loader), as it is not filtered by `autodetect`. Once booted, run *mkinitcpio* on the new machine to rebuild the primary image with the correct modules. If the fallback image fails, try booting into an Arch Linux live CD/USB, chroot into the installation, and run *mkinitcpio* on the new machine. As a last resort, try [manually](Mkinitcpio.md#modules) adding modules to the initramfs.

### Cannot open access to console, the root account is locked

The `systemd` hook [disables the root account](https://gitlab.archlinux.org/archlinux/mkinitcpio/mkinitcpio/-/commit/375bf0c6bfa139100b40ac0ad21b8a5379df7877). To enable the emergency shell, temporarily add `SYSTEMD_SULOGIN_FORCE=1` to the [kernel parameters](Kernel_parameters.md).

Alternatively, you can use [initcpio-hook-shadowcopy](https://aur.archlinux.org/packages/initcpio-hook-shadowcopy/) (AUR), by installing it and adding the `shadowcopy` hook after `systemd` in `/etc/mkinitcpio.conf`, and regenerating initramfs with `mkinitcpio -P`. More documentation is available in [its GitHub repo](https://github.com/iTrooz/initcpio-hook-shadowcopy).

## See also

- Linux Kernel documentation on [initramfs, "What is rootfs?"](https://docs.kernel.org/filesystems/ramfs-rootfs-initramfs.html#what-is-rootfs)
- Linux Kernel documentation on [initrd](https://docs.kernel.org/admin-guide/initrd.html)
- Wikipedia article on [initrd](https://en.wikipedia.org/wiki/initrd)
