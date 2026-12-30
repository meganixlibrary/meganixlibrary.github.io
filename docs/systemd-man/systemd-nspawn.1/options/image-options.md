---
title: "systemd-nspawn(1): Options: Image Options"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd-nspawn.html#Image%20Options"
license: "LGPL-2.1-or-later"
summary: "Spawn a command or OS in a lightweight container"
part_of: "systemd-nspawn.1/options.md"
---

# systemd-nspawn(1): Options: Image Options

## `-D`, `--directory=`

Directory to use as file system root for the container.

If neither `--directory=`, nor `--image=` is specified the directory is determined by searching for a directory named the same as the machine name specified with `--machine=`. See [machinectl(1)](../../machinectl.1.md) section "Files and Directories" for the precise search path.

In place of the directory path a `.v/` versioned directory may be specified, see [systemd.v(7)](../../systemd.v.7.md) for details.

If neither `--directory=`, `--image=`, nor `--machine=` are specified, the current directory will be used. May not be specified together with `--image=`.

## `--template=`

Directory or `btrfs` subvolume to use as template for the container's root directory. If this is specified and the container's root directory (as configured by `--directory=`) does not yet exist it is created as `btrfs` snapshot (if supported) or plain directory (otherwise) and populated from this template tree. Ideally, the specified template path refers to the root of a `btrfs` subvolume, in which case a simple copy-on-write snapshot is taken, and populating the root directory is instant. If the specified template path does not refer to the root of a `btrfs` subvolume (or not even to a `btrfs` file system at all), the tree is copied (though possibly in a 'reflink' copy-on-write scheme — if the file system supports that), which can be substantially more time-consuming. Note that the snapshot taken is of the specified directory or subvolume, including all subdirectories and subvolumes below it, but excluding any sub-mounts. May not be specified together with `--image=` or `--ephemeral`.

Note that this switch leaves hostname, machine ID and all other settings that could identify the instance unmodified.

Added in version 219.

## `-x`, `--ephemeral`

If specified, the container is run with a temporary snapshot of its file system that is removed immediately when the container terminates. May not be specified together with `--template=`.

Note that this switch leaves hostname, machine ID and all other settings that could identify the instance unmodified. Please note that — as with `--template=` — taking the temporary snapshot is more efficient on file systems that support subvolume snapshots or 'reflinks' natively (`btrfs` or new `xfs`) than on more traditional file systems that do not (`ext4`). Note that the snapshot taken is of the specified directory or subvolume, including all subdirectories and subvolumes below it, but excluding any sub-mounts.

With this option no modifications of the container image are retained. Use `--volatile=` (described below) for other mechanisms to restrict persistency of container images during runtime.

Added in version 219.

## `-i`, `--image=`

Disk image to mount the root directory for the container from. Takes a path to a regular file or to a block device node. The file or block device must contain either:

- An MBR partition table with a single partition of type 0x83 that is marked bootable.
- A GUID partition table (GPT) with a single partition of type 0fc63daf-8483-4772-8e79-3d69d8477de4.
- A GUID partition table (GPT) with a marked root partition which is mounted as the root directory of the container. Optionally, GPT images may contain a home and/or a server data partition which are mounted to the appropriate places in the container. All these partitions must be identified by the partition types defined by the [UAPI.2 Discoverable Partitions Specification](https://uapi-group.org/specifications/specs/discoverable_partitions_specification).
- No partition table, and a single file system spanning the whole image.

On GPT images, if an EFI System Partition (ESP) is discovered, it is automatically mounted to `/efi` (or `/boot` as fallback) in case a directory by this name exists and is empty.

Partitions encrypted with LUKS are automatically decrypted. Also, on GPT images dm-verity data integrity hash partitions are set up if the root hash for them is specified using the `--root-hash=` option.

Single file system images (i.e. file systems without a surrounding partition table) can be opened using dm-verity if the integrity data is passed using the `--root-hash=` and `--verity-data=` (and optionally `--root-hash-sig=`) options.

Any other partitions, such as foreign partitions or swap partitions are not mounted. May not be specified together with `--directory=`, `--template=`.

In place of the image path a `.v/` versioned directory may be specified, see [systemd.v(7)](../../systemd.v.7.md) for details.

Added in version 211.

## `--image-policy=policy`

Takes an image policy string as argument, as per [systemd.image-policy(7)](../../systemd.image-policy.7.md). The policy is enforced when operating on the disk image specified via `--image=`, see above. If not specified, defaults to `root=verity+signed+encrypted+unprotected+absent:usr=verity+signed+encrypted+unprotected+absent:home=encrypted+unprotected+absent:srv=encrypted+unprotected+absent:esp=unprotected+absent:xbootldr=unprotected+absent:tmp=encrypted+unprotected+absent:var=encrypted+unprotected+absent`, i.e. all recognized file systems in the image are used, but not the swap partition.

Added in version 254.

## `--mstack=`

Mount stack to mount the root directory for the container from. Takes a path to a directory implementing [systemd.mstack(7)](../../systemd.mstack.7.md). This may be used to run a container of an `overlayfs` assembled from a number of layers, possibly writable and augmented with additional bind mounts.

Added in version 260.

## `--oci-bundle=`

Takes the path to an OCI runtime bundle to invoke, as specified in the [OCI Runtime Specification](https://github.com/opencontainers/runtime-spec/blob/master/spec.md). In this case, no `.nspawn` file is loaded, and the root directory and various settings are read from the OCI runtime JSON data (but data passed on the command line takes precedence).

Added in version 242.

## `--read-only`

Mount the container's root file system (and any other file systems contained in the container image) read-only. This has no effect on additional mounts made with `--bind=`, `--tmpfs=` and similar options. This mode is implied if the container image file or directory is marked read-only itself. It is also implied if `--volatile=` is used. In this case, the container image on disk is strictly read-only, while changes are permitted but kept non-persistently in memory only. For further details, see below.

## `--volatile`, `--volatile=MODE`

Boots the container in volatile mode. When no mode parameter is passed or when mode is specified as `yes`, full volatile mode is enabled. This means the root directory is mounted as a mostly unpopulated `tmpfs` instance, and `/usr/` from the OS tree is mounted into it in read-only mode (the system thus starts up with read-only OS image, but pristine state and configuration, any changes are lost on shutdown). When the mode parameter is specified as `state`, the OS tree is mounted read-only, but `/var/` is mounted as a writable `tmpfs` instance into it (the system thus starts up with read-only OS resources and configuration, but pristine state, and any changes to the latter are lost on shutdown). When the mode parameter is specified as `overlay` the read-only root file system is combined with a writable `tmpfs` instance through `overlayfs`, so that it appears at it normally would, but any changes are applied to the temporary file system only and lost when the container is terminated. When the mode parameter is specified as `no` (the default), the whole OS tree is made available writable (unless `--read-only` is specified, see above).

Note that if one of the volatile modes is chosen, its effect is limited to the root file system (or `/var/` in case of `state`), and any other mounts placed in the hierarchy are unaffected — regardless of whether they are established automatically (e.g. the EFI system partition that might be mounted to `/efi/` or `/boot/`) or explicitly (e.g. through an additional command line option such as `--bind=`, see below). This means, even if `--volatile=overlay` is used changes to `/efi/` or `/boot/` are prohibited in case such a partition exists in the container image operated on, and even if `--volatile=state` is used the hypothetical file `/etc/foobar` is potentially writable if `--bind=/etc/foobar` is used to mount it from outside the read-only container `/etc/` directory.

The `--ephemeral` option is closely related to this setting, and provides similar behaviour by making a temporary, ephemeral copy of the whole OS image and executing that. For further details, see above.

The `--tmpfs=` and `--overlay=` options provide similar functionality, but for specific sub-directories of the OS image only. For details, see below.

This option provides similar functionality for containers as the `systemd.volatile=` kernel command line switch provides for host systems. See [kernel-command-line(7)](../../kernel-command-line.7.md) for details.

Note that setting this option to `yes` or `state` will only work correctly with operating systems in the container that can boot up with only `/usr/` mounted, and are able to automatically populate `/var/` (and `/etc/` in case of `--volatile=yes`). Specifically, this means that operating systems that follow the historic split of `/bin/` and `/lib/` (and related directories) from `/usr/` (i.e. where the former are not symlinks into the latter) are not supported by `--volatile=yes` as container payload. The `overlay` option does not require any particular preparations in the OS, but do note that `overlayfs` behaviour differs from regular file systems in a number of ways, and hence compatibility is limited.

Added in version 216.

## `--root-hash=`

Takes a data integrity (dm-verity) root hash specified in hexadecimal. This option enables data integrity checks using dm-verity, if the used image contains the appropriate integrity data (see above). The specified hash must match the root hash of integrity data, and is usually at least 256 bits (and hence 64 formatted hexadecimal characters) long (in case of SHA256 for example). If this option is not specified, but the image file carries the `user.verity.roothash` extended file attribute (see [xattr(7)](https://man7.org/linux/man-pages/man7/xattr.7.html)), then the root hash is read from it, also as formatted hexadecimal characters. If the extended file attribute is not found (or is not supported by the underlying file system), but a file with the `.roothash` suffix is found next to the image file, bearing otherwise the same name (except if the image has the `.raw` suffix, in which case the root hash file must not have it in its name), the root hash is read from it and automatically used, also as formatted hexadecimal characters.

Note that this configures the root hash for the root file system. Disk images may also contain separate file systems for the `/usr/` hierarchy, which may be Verity protected as well. The root hash for this protection may be configured via the `user.verity.usrhash` extended file attribute or via a `.usrhash` file adjacent to the disk image, following the same format and logic as for the root hash for the root file system described here. Note that there's currently no switch to configure the root hash for the `/usr/` from the command line.

Also see the `RootHash=` option in [systemd.exec(5)](../../systemd.exec.5.md).

Added in version 233.

## `--root-hash-sig=`

Takes a PKCS7 signature of the `--root-hash=` option. The semantics are the same as for the `RootHashSignature=` option, see [systemd.exec(5)](../../systemd.exec.5.md).

Added in version 246.

## `--verity-data=`

Takes the path to a data integrity (dm-verity) file. This option enables data integrity checks using dm-verity, if a root-hash is passed and if the used image itself does not contain the integrity data. The integrity data must be matched by the root hash. If this option is not specified, but a file with the `.verity` suffix is found next to the image file, bearing otherwise the same name (except if the image has the `.raw` suffix, in which case the verity data file must not have it in its name), the verity data is read from it and automatically used.

Added in version 246.

## `--pivot-root=`

Pivot the specified directory to `/` inside the container, and either unmount the container's old root, or pivot it to another specified directory. Takes one of: a path argument — in which case the specified path will be pivoted to `/` and the old root will be unmounted; or a colon-separated pair of new root path and pivot destination for the old root. The new root path will be pivoted to `/`, and the old `/` will be pivoted to the other directory. Both paths must be absolute, and are resolved in the container's file system namespace.

This is for containers which have several bootable directories in them; for example, several ostree(1) deployments. It emulates the behavior of the boot loader and the initrd which normally select which directory to mount as the root and start the container's PID 1 in.

Added in version 233.
