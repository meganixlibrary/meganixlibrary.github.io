---
title: "mkosi"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Mkosi"
license: "GFDL-1.3-or-later"
categories: ["Virtualization"]
revision: 869926
updated: "2026-03-26"
---

# mkosi

**Related articles**

- [systemd](Systemd.md)
- [systemd-nspawn](Systemd-nspawn.md)
- [Linux Containers](Linux_Containers.md)
- [Docker](Docker.md)

[mkosi](https://mkosi.systemd.io/) stands for *Make Operating System Image*, and is a tool for easily building customized OS images. It's a fancy [Python](Python.md) wrapper around dnf, apt, [pacman](https://wiki.archlinux.org/title/Pacman) and zypper that may generate disk images with a number of bells and whistles.

It has nifty features like:

- `no_new_privileges` to build images as an unpriviliged user
- An [Overlay filesystem](Overlay_filesystem.md) to re-use existing distribution package caches reducing disk space requirements
- Deep [Freedesktop.org](Category/Freedesktop.org.md) and [systemd](Systemd.md) integration
- Wide range of output formats like Raw GPT disk image, plain directory, tar, cpio and [USI](https://overhead.neocities.org/blog/build-usi-mkosi/) / UKI.

The project is actively maintained and provides [mkosi(1)](https://man.archlinux.org/man/mkosi.1) for customizing images across various distributions.

On Arch Linux, [mkosi](https://archlinux.org/packages/?name=mkosi) can be used to build bootable Unified Kernel Images ([UKI](Unified_kernel_image.md)), including those signed for [Secure Boot](Unified_Extensible_Firmware_Interface/Secure_Boot.md). Creating images with encrypted LUKS volumes is as straightforward as defining `Passphrase=` in `mkosi.conf`. Package lists can be defined directly in the `mkosi.default` file under the `Packages=` section, and additional files or configuration can be added using overlay directories such as `mkosi.extra/`.

mkosi has a strong focus on developer workflows such as testing, debugging, and producing minimal, production-ready images. A common use case involves adding a `mkosi.default` configuration file to a project (e.g. written in [C](C.md) or [Python](Python.md)), which then allows automated image generation tailored to the project’s needs.

During the build process, mkosi can create a temporary development image that includes headers and tooling, compile the project within it, run tests, and then discard this image. It subsequently builds a second image without development dependencies, containing only the resulting build artifacts and any other explicitly configured packages.

This resulting image is minimal, self-contained, and suitable for deployment via tools such as [RAUC](https://github.com/rauc/rauc), or [OSTree](https://github.com/ostreedev/ostree), making it well-suited for automated provisioning of servers, embedded systems, or IoT targets.

> **Note:** It is highly recommended to run *mkosi* on a [File system](File_systems.md) that supports [reflinks](https://unix.stackexchange.com/questions/631237/in-linux-which-filesystems-support-reflinks) such as [XFS](XFS.md) and [Btrfs](Btrfs.md) and to keep all related directories on the same file system. This allows mkosi to create images very quickly by using reflinks to perform copying via copy-on-write operations.

## Installation

[Install](Help/Reading.md#installation-of-packages) [mkosi](https://archlinux.org/packages/?name=mkosi). Depending on what distribution you want to use in your OS tree/image, install the following packages:

| Distribution | Package |
|---|---|
| Arch | [arch-install-scripts](https://archlinux.org/packages/?name=arch-install-scripts) |
| Debian | [debootstrap](https://archlinux.org/packages/?name=debootstrap), [debian-archive-keyring](https://archlinux.org/packages/?name=debian-archive-keyring), [apt](https://archlinux.org/packages/?name=apt) |
| Ubuntu | [debootstrap](https://archlinux.org/packages/?name=debootstrap), [ubuntu-keyring](https://archlinux.org/packages/?name=ubuntu-keyring), [apt](https://archlinux.org/packages/?name=apt) |
| Fedora | [dnf](https://archlinux.org/packages/?name=dnf) |
| OpenSUSE | [zypper](https://archlinux.org/packages/?name=zypper) |
| CentOS | [dnf-legacy-utils](https://aur.archlinux.org/packages/dnf-legacy-utils/) (AUR) |

## Basic usage

You can create an image by just running it without any arguments:

```
$ mkosi
```

You can specify option as arguments or by editing files in the current folder.

### Create and boot a Debian image

The following example will create a bootable image with the latest Debian version and packages *openssh-client* and *vim* installed. This command requires mkosi's optional dependencies [mtools](https://archlinux.org/packages/?name=mtools) and [systemd-ukify](https://archlinux.org/packages/?name=systemd-ukify). Depending on the image, can also be built by an unprivileged (non-root) user:

```
$ mkosi --distribution debian --release trixie --format disk --checksum --root-password password --include mkosi-vm --package openssh-client,vim --repository-key-fetch=yes --output image.raw
```

[systemd-nspawn](Systemd-nspawn.md) can boot the resulting image:

```
# systemd-nspawn --boot --image image.raw
```

It can also be virtualized with [QEMU](QEMU.md)/KVM or with [systemd-vmspawn(1)](https://man.archlinux.org/man/systemd-vmspawn.1):

```
$ mkosi --output image.raw --qemu-smp 2 qemu
```

You can also write this image to a USB drive and use it to boot your computer.

### Using configuration files

The same Debian image can be created using a configuration file, `mkosi.conf`, and then run mkosi without any arguments:

`mkosi.conf`
```
[Distribution]
Distribution=debian
Release=trixie
RepositoryKeyFetch=true

[Output]
Format=disk
Output=image.raw

[Include]
Include=mkosi-vm

[Content]
Bootable=yes
Packages=openssh-client
         vim
RootPassword=password

[Validation]
Checksum=yes
```

The built-in `mkosi-vm` profile adds the necessary packages in order to run a system and is maintained by the mkosi maintainers.

Downloaded package files and temporary build files are stored in the home cache directory or in `/var/cache/mkosi` and `/var/tmp`.

### Configuration settings

Settings can be specified as command-line arguments or, for example, in a file called `mkosi.conf` in the current directory. The most important settings are:

| Command line | Configuration file | Description |
|---|---|---|
| `--distribution` | `[Distribution]`<br>`Distribution=` | Name of the distribution to install. Supported are: `fedora, debian, ubuntu, arch, opensuse, mageia, centos, openmandriva, rocky, alma` |
| `--release` | `[Distribution]`<br>`Release=` | Version of the distribution: a numeric string or a distribution version name (`trixie, …`) |
| `--format` | `[Output]`<br>`Format=` | Format of the image to create. For example:<br>- **directory**: plain directory<br>- **disk**: image file with GPT partition table<br>- **tar**: tarball of a plain directory |
| `--output` | `[Output]`<br>`Output=` | Name of the image file or directory |
| `--output-directory` | `[Output]`<br>`OutputDirectory=` | Location of the image file or directory (and other generated artifacts) |
| `--bootable` | `[Content]`<br>`Bootable=` | Enable or disable generation of a bootable image: `yes, no` |
| `--package` | `[Content]`<br>`Packages=` | List of packages to be installed into the image: (multi) line and/or comma separated list |
| `--root-password` | `[Content]`<br>`RootPassword=` | Initial root password |

## Usage as initramfs generator

Mkosi provides a [kernel-install](Kernel-install.md) plugin to build an [initramfs](Arch_boot_process.md#initramfs), similarly to [mkinitcpio](Mkinitcpio.md) or [dracut](Dracut.md).

In order to use it, [install](Help/Reading.md#installation-of-packages) [cpio](https://archlinux.org/packages/?name=cpio) and edit the kernel-install [configuration](Kernel-install.md#main-configuration) file:

`/etc/kernel/install.conf`
```
initrd_generator=mkosi-initrd
```

> **Note:** The generated initramfs are much larger than the ones generated by mkinitcpio. The initramfs size can be significantly reduced by configuring zstd compression via the `CompressLevel=` Output option.

## See also

- [Mkosi on Github](https://github.com/systemd/mkosi)
- [Longer introduction by Poettering, one of its developers](https://0pointer.net/blog/mkosi-a-tool-for-generating-os-images.html)
- [A re-introduction to mkosi by Daan De Meyer, the current maintainer](https://0pointer.net/blog/a-re-introduction-to-mkosi-a-tool-for-generating-os-images.html)
- [Building Arch Linux USIs with mkosi](https://overhead.neocities.org/blog/build-usi-mkosi/)
- [Creating Arch Linux rescue image with Secure Boot](https://swsnr.de/archlinux-rescue-image-with-mkosi/)
- [Jelle's video presentation at All Systems Go on creating Arch Linux images using mkosi](https://www.youtube.com/watch?v=SiyUpBwKL0A)
