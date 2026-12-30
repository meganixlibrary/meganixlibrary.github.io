---
title: "Microcode"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Microcode"
license: "GFDL-1.3-or-later"
categories: ["CPU", "Security"]
revision: 885647
updated: "2026-09-15"
---

# Microcode

Processor manufacturers release stability and security updates to the processor [microcode](https://en.wikipedia.org/wiki/Microcode). These updates provide bug fixes that can be critical to the stability of your system. Without them, you may experience spurious crashes or unexpected system halts that can be difficult to track down.

All users with an AMD or Intel CPU should install the microcode updates to ensure system stability. In virtual machines and containers, the microcode updates belongs on the host, not in the guest system.

## Installation

To acquire updated microcode, depending on the processor, [install](Help/Reading.md#installation-of-packages) one of the following packages:

- [amd-ucode](https://archlinux.org/packages/?name=amd-ucode) for AMD processors,
- [intel-ucode](https://archlinux.org/packages/?name=intel-ucode) for Intel processors.

[mkinitcpio](Mkinitcpio.md) and [dracut](Dracut.md) generate [combined initramfs files](Microcode.md#microcode-initramfs-packed-together-with-the-main-initramfs-in-one-file) by default. The microcode will be loaded automatically at boot time.

> **Note:** [Booster](Booster.md) does [not support](https://github.com/anatol/booster/issues/40) generating combined [initramfs](Arch_boot_process.md#initramfs), see the needed [boot loader](Arch_boot_process.md#boot-loader) configuration at [#Microcode in a separate initramfs file](Microcode.md#microcode-in-a-separate-initramfs-file).

## Loading microcode

Microcode updates are usually shipped with the motherboard's firmware and applied during firmware initialization. Since [OEMs](https://en.wikipedia.org/wiki/Original_equipment_manufacturer) might not release firmware updates in a timely fashion and old systems do not get new firmware updates at all, the ability to apply CPU microcode updates during boot was added to the Linux kernel. [The Linux microcode loader](https://docs.kernel.org/arch/x86/microcode.html) supports three loading methods:

1. **Built-in microcode** can be compiled into the kernel and then applied by the early loader.
2. [Early loading](Microcode.md#early-loading) updates the microcode very early during boot, before the [initramfs](Arch_boot_process.md#initramfs) stage, and is preferred over late loading. This is mandatory for CPUs with severe hardware bugs, like the Intel Haswell and Broadwell processor families.
3. [Late loading](Microcode.md#late-loading) (which [may](https://git.kernel.org/torvalds/c/9407bda845dd19756e276d4f3abc15a20777ba45) be [dangerous](https://docs.kernel.org/arch/x86/microcode.html#why-is-late-loading-dangerous)) updates the microcode after booting which could be too late since the CPU might have already tried to use a faulty instruction. Even if already using early loading, late loading can still be used to apply a newer microcode update without needing to reboot.

### Early loading

The kernel's early loader expects microcode update files in `/kernel/x86/microcode/GenuineIntel.bin` or `/kernel/x86/microcode/AuthenticAMD.bin` inside an uncompressed CPIO archive (initramfs image).

The early initramfs image can be combined with the main initramfs image into one file and passed as a single initramfs to the kernel (via the `initrd=` kernel command line option by your boot loader or when packed in a unified kernel image) or it can exist as a separate file in which case multiple `initrd=` kernel command line options need to be used. In both cases, the uncompressed CPIO archive with the microcode **must** be placed before the main initramfs.

Note that because of the wide variability in users' early-boot configuration, microcode updates may not be triggered automatically by Arch's default configuration.

#### Custom built kernels

In order for early loading to work in [custom kernels](Kernel/Arch_build_system.md), "CPU microcode loading support" needs to be compiled into the kernel, **not** compiled as a module. This will enable the "Early load microcode" prompt which should be set to `Y`.

```
CONFIG_BLK_DEV_INITRD=Y
CONFIG_MICROCODE=y
```

#### Microcode initramfs packed together with the main initramfs in one file

The uncompressed microcode CPIO can be [prepended into the initramfs](https://docs.kernel.org/arch/x86/microcode.html#early-load-microcode) and used as a single initramfs file. This method is preferred over [#Microcode in a separate initramfs file](Microcode.md#microcode-in-a-separate-initramfs-file) since no additional boot parameter configuration is necessary.

> **Tip:** You can optionally add `boot/*-ucode.img` to [NoExtract](https://wiki.archlinux.org/title/Pacman#Skip_files_from_being_installed_to_system) in `/etc/pacman.conf`, since the microcode files will be picked up directly from `/usr/lib/firmware/*-ucode/`.

##### mkinitcpio

For [mkinitcpio](Mkinitcpio.md) to generate an initramfs file that includes microcode, make sure `microcode` is in the `HOOKS` array in `/etc/mkinitcpio.conf`.

If the `autodetect` hook precedes `microcode`, then only the microcode for the current CPU will be included. To include all CPU microcode files that can be found on the system, move the `microcode` hook before `autodetect` or remove the `autodetect` hook entirely.

When generating the initramfs, *mkinitcpio* will show:

```
-> Early uncompressed CPIO image generation successful
```

You can verify the initramfs includes the microcode update files with [lsinitcpio(1)](https://man.archlinux.org/man/lsinitcpio.1). E.g., for [linux](https://archlinux.org/packages/?name=linux):

`# lsinitcpio --early /boot/initramfs-linux.img | grep microcode`
```
kernel/x86/microcode/
kernel/x86/microcode/AuthenticAMD.bin
```

For a [unified kernel image](Unified_kernel_image.md) you can use:

`# lsinitcpio --early /esp/EFI/linux/arch-linux.efi | grep microcode`
```
kernel/x86/microcode/
kernel/x86/microcode/AuthenticAMD.bin
```

##### dracut

For [dracut](Dracut.md), see [dracut.conf(5) § DESCRIPTION](https://man.archlinux.org/man/dracut.conf.5#DESCRIPTION).

#### Microcode in a separate initramfs file

> **Note:** Early microcode updates must otherwise be enabled by adding `/boot/amd-ucode.img` or `/boot/intel-ucode.img` as the **first** initramfs in the boot loader configuration file—**before** the normal initramfs file. See below for instructions for common boot loaders.

In the following sections replace `cpu_manufacturer` with your CPU manufacturer, i.e. `amd` or `intel`.

##### GRUB

*grub-mkconfig* will automatically detect the microcode update and configure [GRUB](GRUB.md) appropriately. After installing the microcode package, regenerate the GRUB configuration to activate loading the microcode update by running:

```
# grub-mkconfig -o /boot/grub/grub.cfg
```

Alternatively, users that manage their GRUB configuration file manually can add `/boot/cpu_manufacturer-ucode.img` (or `/cpu_manufacturer-ucode.img` if `/boot` is a separate partition) as follows:

`/boot/grub/grub.cfg`
```
...
echo 'Loading initial ramdisk'
initrd	/boot/cpu_manufacturer-ucode.img /boot/initramfs-linux.img
...
```

Repeat it for each menu entry.

##### systemd-boot

Use the `initrd` option to load the microcode, before the initial ramdisk, as follows:

`/boot/loader/entries/entry.conf`
```
title   Arch Linux
linux   /vmlinuz-linux
initrd  /cpu_manufacturer-ucode.img
initrd  /initramfs-linux.img
...
```

The latest microcode `cpu_manufacturer-ucode.img` must be available at boot time in your [EFI system partition](EFI_system_partition.md) (ESP). The ESP must be mounted as `/boot` in order to have the microcode updated every time [amd-ucode](https://archlinux.org/packages/?name=amd-ucode) or [intel-ucode](https://archlinux.org/packages/?name=intel-ucode) is updated. Otherwise, copy `/boot/cpu_manufacturer-ucode.img` to your ESP at every update of the microcode package.

##### EFISTUB

Append two `initrd=` options:

```
initrd=\cpu_manufacturer-ucode.img initrd=\initramfs-linux.img
```

##### rEFInd

> **Tip:** Users who previously did not specify an `initrd` kernel parameter need to follow the steps described in [rEFInd#Configuration](REFInd.md#configuration) to enable the passing of multiple `initrd` parameters.

Edit boot options in `/boot/refind_linux.conf` and add an `initrd=` option for the microcode image as the first `initrd` argument passed. Use either `initrd=boot\cpu_manufacturer-ucode.img` or `initrd=cpu_manufacturer-ucode.img` depending if the files in `/boot` are in the root of a separate partition.

The microcode is required to be the first initramfs declared for the boot options list. For example:

```
"Boot using default options"  "root=PARTUUID=XXXXXXXX-XXXX-XXXX-XXXX-XXXXXXXXXXXX rw add_efi_memmap initrd=boot\cpu_manufacturer-ucode.img initrd=boot\initramfs-%v.img"
```

###### Manual boot stanzas

Users employing [manual stanzas](REFInd.md#for-manual-boot-stanzas) in `esp/EFI/refind/refind.conf` to define kernels should add the `initrd=` parameter with the proper path within the boot partition. This parameter is required as part of the options line, and not in the main part of the stanza. E.g.:

```
options  "root=PARTUUID=XXXXXXXX-XXXX-XXXX-XXXX-XXXXXXXXXXXX rw add_efi_memmap initrd=boot\cpu_manufacturer-ucode.img"
```

##### Syslinux

> **Note:** There must be no spaces between the `cpu_manufacturer-ucode.img` and `initramfs-linux.img` initramfs files. The `INITRD` line must be exactly as illustrated below.

Multiple initramfs files can be separated by commas in `/boot/syslinux/syslinux.cfg`:

```
LABEL arch
    MENU LABEL Arch Linux
    LINUX ../vmlinuz-linux
    INITRD ../cpu_manufacturer-ucode.img,../initramfs-linux.img
...
```

##### LILO

[LILO](LILO.md) and potentially other old boot loaders do not support multiple initramfs images. Follow the [#Microcode initramfs packed together with the main initramfs in one file](Microcode.md#microcode-initramfs-packed-together-with-the-main-initramfs-in-one-file) method instead.

##### Limine

For [Limine](Limine.md) you will just need to add the path to the microcode through the `MODULE_PATH` option in your [limine.conf](Limine.md#configuration) file. Here is an example:

`limine.conf`
```
default_entry: 1
timeout: 3

/Arch
    comment: Arch Linux

    protocol: linux
    kernel_path: boot():/vmlinuz-linux
    kernel_cmdline: root=UUID=c0748521-eca9-4f38-989c-43811b6e39a1 rw loglevel=3
    module_path: boot():/cpu_manufacturer-ucode.img
    module_path: boot():/initramfs-linux.img
```

### Late loading

> **Warning:** Late microcode loading is [considered](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=9784edd73a08ea08d0ce5606e1f0f729df688c59) dangerous, using it will [taint](https://docs.kernel.org/admin-guide/tainted-kernels.html) the kernel.

Late loading of microcode updates happens after the system has booted. It uses files in `/usr/lib/firmware/amd-ucode/` and `/usr/lib/firmware/intel-ucode/`. The microcode update files are provided by [amd-ucode](https://archlinux.org/packages/?name=amd-ucode) and [intel-ucode](https://archlinux.org/packages/?name=intel-ucode), respectively.

Late loading requires the kernel to be built with `CONFIG_MICROCODE_LATE_LOADING=y`, which is not the case for Arch [officially supported kernels](Kernel.md#officially-supported-kernels) at the moment. [\[1\]](https://gitlab.archlinux.org/archlinux/packaging/packages/linux/-/blob/8d50b29ca6b927096ecf678cec193fc230b447cd/config#L462)

#### Late loading microcode updates

To manually reload the microcode, e.g. after updating the microcode files in `/usr/lib/firmware/amd-ucode/` or `/usr/lib/firmware/intel-ucode/`, run:

```
# echo 1 > /sys/devices/system/cpu/microcode/reload
```

This allows to apply newer microcode updates without rebooting the system.

## Verifying that microcode got updated on boot

Check the kernel messages with *journalctl* to see if the microcode has been updated:

```
# journalctl -k --grep='microcode:'
```

One should see something similar to the following on every boot, indicating that microcode is updated very early on:

```
kernel: microcode: Current revision: 0x00000012
kernel: microcode: Updated early from: 0x0000000e
```

It is entirely possible, particularly with newer hardware, that there is no microcode update for the CPU.

On AMD systems using late loading the output will show the version of the old microcode before reloading the microcode and the new one once it is reloaded.

## Which CPUs accept microcode updates

Users may consult either Intel's repository or Gentoo's wiki on AMD at the following links to see if a particular model is supported:

- [Gentoo:AMD microcode#Microcode firmware files](https://wiki.gentoo.org/wiki/AMD_microcode#Microcode_firmware_files).
- [Intel's Github repository](https://www.intel.com/content/www/us/en/developer/articles/technical/software-security-guidance/secure-coding/loading-microcode-os.html).

### Current microcode version

You can acquire current running microcode version in one of the following ways:

```
# lscpu | grep 'Microcode version:'
```

```
# grep 'microcode' /proc/cpuinfo
```

```
# journalctl -k --grep='microcode:'
```

### Detecting available microcode update

For Intel, it is possible to find out if the `/usr/lib/firmware/intel-ucode/` contains microcode for the running CPU with [iucode_tool(8)](https://man.archlinux.org/man/iucode_tool.8).

1. [Install](Help/Reading.md#installation-of-packages) [intel-ucode](https://archlinux.org/packages/?name=intel-ucode) and [iucode-tool](https://archlinux.org/packages/?name=iucode-tool)
2. Load the `cpuid` kernel module:
   ```
   # modprobe cpuid
   ```
3. Search it for your cpuid:
   ```
   $ iucode_tool -lS /usr/lib/firmware/intel-ucode/
   ```
4. If an update is available, it should show up below *selected microcodes*
5. Compare to the [current microcode version](Microcode.md#current-microcode-version).

For AMD, it can be done manually.

1. Find out family, model and stepping of the CPU. For example, by running the following command:
   ```
   # journalctl -k --grep='CPU0:'
   ```

   Look at the output part like `(family: 0x15, model: 0x10, stepping: 0x1)`.
2. Match the values accordingly with the list from [amd-ucode README](https://gitlab.com/kernel-firmware/linux-firmware/-/blob/main/amd-ucode/README).
3. If matched, compare the [current microcode version](Microcode.md#current-microcode-version) with the listed `Patch` value.

> **Note:** You can also use [lscpu(1)](https://man.archlinux.org/man/lscpu.1) or `/proc/cpuinfo` output to get family, model and stepping. But you will need to convert the values into hexadecimal.

## Disable microcode loader

In case an updated CPU microcode causes issues, you may want to temporarily disable the microcode loader to allow successfully booting and downgrading the package. To disable the kernel's microcode loader, specify the `dis_ucode_ldr` [kernel parameter](Kernel_parameters.md).

## See also

- [Updating microcodes – Experiences in the community](https://flossexperiences.wordpress.com/2013/11/17/updating-microcodes/)
- [Notes on Intel Microcode updates – Ben Hawkes](http://inertiawar.com/microcode/)
- [Kernel microcode loader – kernel documentation](https://docs.kernel.org/arch/x86/microcode.html)
- [Erratum found in Haswell/Broadwell – AnandTech](https://www.anandtech.com/show/8376/intel-disables-tsx-instructions-erratum-found-in-haswell-haswelleep-broadwelly)
- [iucode-tool GitLab project](https://gitlab.com/iucode-tool/iucode-tool)
- [Intel, AMD, VIA & Freescale CPU Microcode Repositories](https://github.com/platomav/CPUMicrocodes)
- [CPUID dumps](http://users.atw.hu/instlatx64/)
