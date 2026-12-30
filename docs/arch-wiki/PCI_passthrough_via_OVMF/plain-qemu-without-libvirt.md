---
title: "PCI passthrough via OVMF: Plain QEMU without libvirt"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/PCI_passthrough_via_OVMF#Plain_QEMU_without_libvirt"
license: "GFDL-1.3-or-later"
categories: ["Virtualization"]
revision: 883556
updated: "2026-08-18"
part_of: "PCI_passthrough_via_OVMF.md"
---

# PCI passthrough via OVMF: Plain QEMU without libvirt

Instead of setting up a virtual machine with the help of libvirt, plain QEMU commands with custom parameters can be used for running the virtual machine intended to be used with PCI passthrough. This is desirable for some use cases like scripted setups, where the flexibility for usage with other scripts is needed.

To achieve this after [#Setting up IOMMU](setting-up-iommu.md) and [#Isolating the GPU](isolating-the-gpu.md), follow the [QEMU](../QEMU.md) article to setup the virtualized environment, [enable KVM](../QEMU/running-a-virtualized-system.md#enabling-kvm) on it and use the flag `-device vfio-pci,host=07:00.0` replacing the identifier (07:00.0) with your actual device's ID that you used for the GPU isolation earlier.

For utilizing the OVMF firmware, make sure the [edk2-ovmf](https://archlinux.org/packages/?name=edk2-ovmf) package is installed, copy the UEFI variables from `/usr/share/edk2/x64/OVMF_VARS.4m.fd` to temporary location like `/tmp/my_OVMF_VARS.4m.fd` and finally specify the OVMF paths by appending the following parameters to the QEMU command (order matters):

- `-drive if=pflash,format=raw,readonly=on,file=/usr/share/edk2/x64/OVMF_CODE.4m.fd` for the actual OVMF firmware binary, note the readonly option
- `-drive if=pflash,format=raw,file=/tmp/my_OVMF_VARS.4m.fd` for the variables

> **Note:**
> - Make sure that `OVMF_CODE.4m.fd` is given as a command line parameter before `my_OVMF_VARS.4m.fd`. The boot sequence will fail otherwise.
> - QEMU's default SeaBIOS can be used instead of OVMF, but it is not recommended as it can cause issues with passthrough setups.

It is recommended to study the QEMU article for ways to enhance the performance by using the [virtio drivers](../QEMU/using-virtio-drivers.md) and other further configurations for the setup.

You also might have to use the `-cpu host,kvm=off` parameter to forward the host's CPU model info to the virtual machine and fool the virtualization detection used by Nvidia's and possibly other manufacturers' device drivers trying to block the full hardware usage inside a virtualized system.
