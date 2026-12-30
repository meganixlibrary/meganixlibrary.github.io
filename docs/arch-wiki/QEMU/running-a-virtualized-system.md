---
title: "QEMU: Running a virtualized system"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/QEMU#Running_a_virtualized_system"
license: "GFDL-1.3-or-later"
categories: ["Emulation", "Hypervisors"]
revision: 887944
updated: "2026-10-15"
part_of: "QEMU.md"
---

# QEMU: Running a virtualized system

`qemu-system-*` binaries (for example `qemu-system-i386` or `qemu-system-x86_64`, depending on guest's architecture) are used to run the virtualized guest. The usage is:

```
$ qemu-system-x86_64 options disk_image
```

Options are the same for all `qemu-system-*` binaries, see [qemu(1)](https://man.archlinux.org/man/qemu.1) for documentation of all options.

Usually, if an option has many possible values, you can use

```
$ qemu-system-x86_64 option help
```

to list all possible values. If it supports properties, you can use

```
$ qemu-system-x86_64 option value,help
```

to list all available properties.

For example:

```
$ qemu-system-x86_64 -machine help
$ qemu-system-x86_64 -machine q35,help
$ qemu-system-x86_64 -device help
$ qemu-system-x86_64 -device qxl,help
```

You can use these methods and the [qemu(1)](https://man.archlinux.org/man/qemu.1) documentation to understand the options used in the following sections.

By default, QEMU will show the virtual machine's video output in a window. One thing to keep in mind: when you click inside the QEMU window, the mouse pointer is grabbed. To release it, press `Ctrl+Alt+g`.

> **Warning:** QEMU should never be run as root. If you must launch it in a script as root, you should use the `-run-with user=user` option to make QEMU drop root privileges.

## Enabling KVM

KVM (*Kernel-based Virtual Machine*) full virtualization must be supported by your Linux kernel and your hardware, and necessary [kernel modules](../Kernel_module.md) must be loaded. See [KVM](../KVM.md) for more information.

To start QEMU in KVM mode, append `-accel kvm` to the additional start options. To check if KVM is enabled for a running virtual machine, enter the [#QEMU monitor](qemu-monitor.md) and type `info kvm`.

> **Note:**
> - The argument `accel=kvm` of the `-machine` option is equivalent to the `-enable-kvm` or the `-accel kvm` option.
> - CPU model `host` requires KVM.
> - If you start your virtual machine with a GUI tool and experience very bad performance, you should check for proper KVM support, as QEMU may be falling back to software emulation.
> - KVM needs to be enabled in order to start Windows 7 or Windows 8 properly without a *blue screen*.

## Enabling IOMMU (Intel VT-d/AMD-Vi) support

First enable IOMMU, see [PCI passthrough via OVMF#Setting up IOMMU](../PCI_passthrough_via_OVMF/setting-up-iommu.md).

Add `-device intel-iommu` to create the IOMMU device:

```
$ qemu-system-x86_64 -enable-kvm -machine q35 -device intel-iommu -cpu host ..
```

> **Note:** On Intel CPU based systems creating an IOMMU device in a QEMU guest with `-device intel-iommu` will disable PCI passthrough with an error like:
> ```
> Device at bus pcie.0 addr 09.0 requires iommu notifier which is currently not supported by intel-iommu emulation
> ```
>
> While adding the kernel parameter `intel_iommu=on` is still needed for remapping IO (e.g. [PCI passthrough with vfio-pci](../PCI_passthrough_via_OVMF/isolating-the-gpu.md)), `-device intel-iommu` should not be set if PCI passthrough is required.

## Booting in UEFI mode

The default firmware used by QEMU is [SeaBIOS](https://seabios.org/), which is a Legacy BIOS implementation. QEMU uses `/usr/share/qemu/bios-256k.bin` (provided by the [seabios](https://archlinux.org/packages/?name=seabios) package) as a default read-only (ROM) image. You can use the `-bios` argument to select another firmware file. However, UEFI requires writable memory to work properly, so you need to emulate [PC System Flash](https://wiki.qemu.org/Features/PC_System_Flash) instead.

[OVMF](https://github.com/tianocore/tianocore.github.io/wiki/OVMF) is a TianoCore project to enable UEFI support for Virtual Machines. It can be [installed](../Help/Reading.md#installation-of-packages) with the [edk2-ovmf](https://archlinux.org/packages/?name=edk2-ovmf) package.

There are two ways to use OVMF as a firmware. The first is to copy `/usr/share/edk2/x64/OVMF.4m.fd`, make it writable and use as a pflash drive:

```
-drive if=pflash,format=raw,file=/copy/of/OVMF.4m.fd
```

All changes to the UEFI settings will be saved directly to this file.

Another and more preferable way is to split OVMF into two files. The first one will be read-only and store the firmware executable, and the second one will be used as a writable variable store. The advantage is that you can use the firmware file directly without copying, so it will be updated automatically by [pacman](https://wiki.archlinux.org/title/Pacman).

Use `/usr/share/edk2/x64/OVMF_CODE.4m.fd` as a first read-only pflash drive. Copy `/usr/share/edk2/x64/OVMF_VARS.4m.fd`, make it writable and use as a second writable pflash drive:

```
-drive if=pflash,format=raw,readonly=on,file=/usr/share/edk2/x64/OVMF_CODE.4m.fd \
-drive if=pflash,format=raw,file=/copy/of/OVMF_VARS.4m.fd
```

### Enabling Secure Boot

To enable Secure Boot, you must use OVMF firmware files that have Secure Boot keys installed, which is not provided by the upstream project[\[1\]](https://github.com/tianocore/edk2/blob/47e28a6d449c51f10d89e961c3c1afcfdfd99668/OvmfPkg/README#L137).

Unlike some other Linux distributions, Arch Linux does not currently provide its own firmware files that are pre-enrolled with Secure Boot enabled; see [archlinux/packaging/packages/edk2#1](https://gitlab.archlinux.org/archlinux/packaging/packages/edk2/-/issues/1) for more info. Although the firmware file `/usr/share/edk2/x64/OVMF_CODE.secboot.4m.fd` exists and appears to support Secure Boot, it does not. Using it will result in a non-bootable virtual system until you swap it with another firmware file (or your previous one) to make it bootable again.

A simple workaround is to use Fedora's [edk2-ovmf](https://packages.fedoraproject.org/pkgs/edk2/edk2-ovmf/) package (which already comes with Secure Boot):

- [Install](../Help/Reading.md#installation-of-packages) [edk2-ovmf-fedora](https://aur.archlinux.org/packages/edk2-ovmf-fedora/) (AUR).
- Use either `/usr/share/edk2/ovmf/OVMF_CODE.secboot.fd` or `/usr/share/edk2/ovmf/OVMF_CODE_4M.secboot.qcow2` as your firmware file.
- If you need NVRAM (optional for Windows 10 and 11 machines), use `/usr/share/edk2/ovmf/OVMF_VARS.secboot.fd` or `/usr/share/edk2/ovmf/OVMF_VARS_4M.secboot.qcow2` as your template.
- Ensure QEMU is using the `q35` chipset machine type (`-machine q35`).

With that, Secure Boot is now enabled on your virtual machines.

Alternatively, you can provide your own OVMF files and manually enroll those with your own keys. See [KVM#Secure Boot](../KVM.md#secure-boot) on how to do this.

> **Tip:** A more cumbersome (although slightly more upstream-aligned) workaround to manually enroll keys in a vanilla `OVMF_VARS` file is described in [\[2\]](https://bbs.archlinux.org/viewtopic.php?pid=2212587#p2212587).

## Trusted Platform Module emulation

QEMU can emulate [Trusted Platform Module](../Trusted_Platform_Module.md), which is required by some systems such as Windows 11 (which requires TPM 2.0).

[Install](../Help/Reading.md#installation-of-packages) the [swtpm](https://archlinux.org/packages/?name=swtpm) package, which provides a software TPM implementation. Create some directory for storing TPM data (`/path/to/mytpm` will be used as an example). Run this command to start the emulator:

```
$ swtpm socket --tpm2 --tpmstate dir=/path/to/mytpm --ctrl type=unixio,path=/path/to/mytpm/swtpm-sock
```

`/path/to/mytpm/swtpm-sock` will be created by *swtpm*: this is a UNIX socket to which QEMU will connect. You can put it in any directory.

By default, *swtpm* starts a TPM version 1.2 emulator. The `--tpm2` option enables TPM 2.0 emulation.

Finally, add the following options to QEMU:

```
-chardev socket,id=chrtpm,path=/path/to/mytpm/swtpm-sock \
-tpmdev emulator,id=tpm0,chardev=chrtpm \
-device tpm-tis,tpmdev=tpm0
```

and TPM will be available inside the virtual machine. After shutting down the virtual machine, *swtpm* will be automatically terminated.

See [the QEMU documentation](https://www.qemu.org/docs/master/specs/tpm.html) for more information.

If guest OS still does not recognize the TPM device, try to adjust *CPU Models and Topology* options. It might cause problem.

In case you want to install Windows 11 25H2 and setup claims it does not recognise a TPM 2.0 device even though you started swtpm with the *--tpm2* command line argument you might have the wrong edk2-ovmf secure boot UEFI file combination. Make sure you use the **4M** variant:

```
 -drive if=pflash,format=raw,readonly=on,file=/usr/share/edk2-ovmf-fedora/edk2/ovmf/OVMF_CODE_4M.secboot.fd \
 -drive if=pflash,format=raw,file=/usr/share/edk2-ovmf-fedora/edk2/ovmf/OVMF_VARS_4M.secboot.fd
```

Also make sure to convert the qcow2 files to fd (raw) as they are not shipped with the package:

```
 qemu-img convert -f qcow2 -O raw infile.qcow2 outfile.fd
```
