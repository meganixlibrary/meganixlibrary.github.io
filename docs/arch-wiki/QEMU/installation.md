---
title: "QEMU: Installation"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/QEMU#Installation"
license: "GFDL-1.3-or-later"
categories: ["Emulation", "Hypervisors"]
revision: 887944
updated: "2026-10-15"
part_of: "QEMU.md"
---

# QEMU: Installation

[Install](../Help/Reading.md#installation-of-packages) the [qemu-full](https://archlinux.org/packages/?name=qemu-full) package (or [qemu-base](https://archlinux.org/packages/?name=qemu-base) for the version without GUI and [qemu-desktop](https://archlinux.org/packages/?name=qemu-desktop) for the version with only x86_64 emulation by default) and below optional packages for your needs:

- [qemu-block-iscsi](https://archlinux.org/packages/?name=qemu-block-iscsi) - [iSCSI](../ISCSI.md) block support
- [samba](https://archlinux.org/packages/?name=samba) - [SMB/CIFS](../Samba.md) server support

Alternatively, [qemu-user-static](https://archlinux.org/packages/?name=qemu-user-static) exists as a usermode and static variant.

## QEMU variants

QEMU is offered in several variants suited for different use cases.

As a first classification, QEMU is offered in full-system and usermode emulation modes:

- **Full-system emulation**

  In this mode, QEMU emulates a full system, including one or several processors and various peripherals. It is more accurate but slower, and does not require the emulated OS to be Linux.

  QEMU commands for full-system emulation are named `qemu-system-target_architecture`, e.g. `qemu-system-x86_64` for emulating [x86_64](https://en.wikipedia.org/wiki/x86_64) CPUs, `qemu-system-i386` for Intel [32-bit x86](https://en.wikipedia.org/wiki/i386) CPUs, `qemu-system-arm` for [ARM (32 bits)](https://en.wikipedia.org/wiki/ARM_architecture_family#32-bit_architecture), `qemu-system-aarch64` for [ARM64](https://en.wikipedia.org/wiki/AArch64), etc.

  If the target architecture matches the host CPU, this mode may still benefit from a significant speedup by using a hypervisor like [KVM](running-a-virtualized-system.md#enabling-kvm) or Xen.
- **[Usermode emulation](https://www.qemu.org/docs/master/user/main.html)**

  In this mode, QEMU is able to invoke a Linux executable compiled for a (potentially) different architecture by leveraging the host system resources. There may be compatibility issues, e.g. some features may not be implemented, dynamically linked executables will not work out of the box (see [#Chrooting into arm/arm64 environment from x86_64](tips-and-tricks.md#chrooting-into-armarm64-environment-from-x86_64) to address this) and only Linux is supported (although [Wine may be used](https://gitlab.winehq.org/wine/wine/-/wikis/Emulation) for running Windows executables).

  QEMU commands for usermode emulation are named `qemu-target_architecture`, e.g. `qemu-x86_64` for emulating 64-bit CPUs.

QEMU is offered in dynamically-linked and statically-linked variants:

- **Dynamically-linked (default)**: `qemu-*` commands depend on the host OS libraries, so executables are smaller.
- **Statically-linked**: `qemu-*` commands can be copied to any Linux system with the same architecture.

In the case of Arch Linux, full-system emulation is offered as:

- **Non-headless (default)**: This variant enables GUI features that require additional dependencies (like SDL or GTK).
- **Headless**: This is a slimmer variant that does not require GUI (this is suitable e.g. for servers).

Note that headless and non-headless versions install commands with the same name (e.g. `qemu-system-x86_64`) and thus cannot be both installed at the same time.

## Details on packages available in Arch Linux

- The [qemu-desktop](https://archlinux.org/packages/?name=qemu-desktop) package provides the `x86_64` architecture emulators for full-system emulation (`qemu-system-x86_64`). The [qemu-emulators-full](https://archlinux.org/packages/?name=qemu-emulators-full) package provides the `x86_64` usermode variant (`qemu-x86_64`) and also for the rest of supported architectures it includes both full-system and usermode variants (e.g. `qemu-system-arm` and `qemu-arm`).
- The headless versions of these packages (only applicable to full-system emulation) are [qemu-base](https://archlinux.org/packages/?name=qemu-base) (`x86_64`-only) and [qemu-emulators-full](https://archlinux.org/packages/?name=qemu-emulators-full) (rest of architectures).
- Full-system emulation can be expanded with some QEMU modules present in separate packages: [qemu-block-iscsi](https://archlinux.org/packages/?name=qemu-block-iscsi) and [qemu-guest-agent](https://archlinux.org/packages/?name=qemu-guest-agent).
- [qemu-user-static](https://archlinux.org/packages/?name=qemu-user-static) provides a usermode and static variant for all target architectures supported by QEMU. The installed QEMU commands are named `qemu-target_architecture-static`, for example, `qemu-x86_64-static` for intel 64-bit CPUs.

> **Note:** At present, Arch does not offer a full-system mode and statically linked variant (neither officially nor via AUR), as this is usually not needed.
