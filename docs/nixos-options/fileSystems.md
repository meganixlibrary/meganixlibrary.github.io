---
title: "fileSystems"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=fileSystems"
license: "MIT"
options: 21
---

# fileSystems

## `fileSystems`

The file systems to be mounted. It must include an entry for the root directory (`mountPoint = "/"`). Each entry in the list is an attribute set with the following fields: `mountPoint`, `device`, `fsType` (a file system type recognised by `mount`), and `options` (the mount options passed to `mount` using the `-o` flag; defaults to `[ "defaults" ]`).

Instead of specifying `device`, you can also specify a volume label (`label`) for file systems that support it, such as ext2/ext3 (see `mke2fs -L`).

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "/".device = "/dev/hda1";
  "/data" = {
    device = "/dev/hda2";
    fsType = "ext3";
    options = [ "data=journal" ];
  };
  "/bigdisk".label = "bigdisk";
}
```

**Declared in:** [nixos/modules/tasks/filesystems/overlayfs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/filesystems/overlayfs.nix), [nixos/modules/tasks/filesystems.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/filesystems.nix), [nixos/modules/tasks/encrypted-devices.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/encrypted-devices.nix), [nixos/modules/system/boot/stage-1.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/stage-1.nix)

## `fileSystems.<name>.enable`

Whether to enable the filesystem mount.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/tasks/filesystems.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/filesystems.nix)

## `fileSystems.<name>.autoFormat`

If the device does not currently contain a filesystem (as determined by `blkid`), then automatically format it with the filesystem type specified in `fsType`. Use with caution.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/tasks/filesystems.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/filesystems.nix)

## `fileSystems.<name>.autoResize`

If set, the filesystem is grown to its maximum size before being mounted. (This is typically the size of the containing partition.) This is currently only supported for ext2/3/4 filesystems that are mounted during early boot.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/tasks/filesystems.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/filesystems.nix)

## `fileSystems.<name>.depends`

List of paths that should be mounted before this one. This filesystem's `device` and `mountPoint` are always checked and do not need to be included explicitly. If a path is added to this list, any other filesystem whose mount point is a parent of the path will be mounted before this filesystem. The paths do not need to actually be the `mountPoint` of some other filesystem.

This is useful for mounts which require keys and/or configuration files residing on another filesystem.

**Type:** `list of string (with check: non-empty without trailing slash)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "/persist"
]
```

**Declared in:** [nixos/modules/tasks/filesystems.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/filesystems.nix)

## `fileSystems.<name>.device`

The device as passed to `mount`.

This can be any of:

- a filename of a block special device such as `/dev/sdc3`
- a tag such as `UUID=fdd68895-c307-4549-8c9c-90e44c71f5b7`
- (for bind mounts only) the source path
- something else depending on the `fsType`. For example, `nfs` device may look like `knuth.cwi.nl:/dir`

This is called `device` in [`mount(8)`](https://man.archlinux.org/man/mount.8) and `fs_spec` in [`fstab(5)`](https://man.archlinux.org/man/fstab.5).

**Type:** `null or string (with check: non-empty)`

**Default:**

```nix
null
```

**Example:**

```nix
"/dev/sda"
```

**Declared in:** [nixos/modules/tasks/filesystems.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/filesystems.nix)

## `fileSystems.<name>.encrypted.enable`

The block device is backed by an encrypted one, adds this device as a initrd luks entry.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/tasks/encrypted-devices.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/encrypted-devices.nix)

## `fileSystems.<name>.encrypted.blkDev`

Location of the backing encrypted device.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"/dev/sda1"
```

**Declared in:** [nixos/modules/tasks/encrypted-devices.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/encrypted-devices.nix)

## `fileSystems.<name>.encrypted.keyFile`

Path to a keyfile used to unlock the backing encrypted device. When systemd stage 1 is not enabled, at the time this keyfile is accessed, the `neededForBoot` filesystems (see `utils.fsNeededForBoot`) will have been mounted under `/mnt-root`, so the keyfile path should usually start with "/mnt-root/". When systemd stage 1 is enabled, `fsNeededForBoot` file systems will be mounted as needed under `/sysroot`, and the keyfile will not be accessed until its requisite mounts are done.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"/mnt-root/root/.swapkey"
```

**Declared in:** [nixos/modules/tasks/encrypted-devices.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/encrypted-devices.nix)

## `fileSystems.<name>.encrypted.label`

Label of the unlocked encrypted device. Set `fileSystems.<name?>.device` to `/dev/mapper/<label>` to mount the unlocked device.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"rootfs"
```

**Declared in:** [nixos/modules/tasks/encrypted-devices.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/encrypted-devices.nix)

## `fileSystems.<name>.fsType`

Type of the file system.

This is the `fstype` passed to `-t` in the [`mount(8)`](https://man.archlinux.org/man/mount.8) command, and is called `fs_vfstype` in [`fstab(5)`](https://man.archlinux.org/man/fstab.5).

**Type:** `string (with check: non-empty)`

**Example:**

```nix
"ext3"
```

**Declared in:** [nixos/modules/tasks/filesystems.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/filesystems.nix)

## `fileSystems.<name>.label`

Label of the device. This simply sets `device` to `/dev/disk/by-label/${label}`. Note that devices will not have a label unless they contain a filesystem which supports labels, such as ext4 or fat32.

**Type:** `null or string (with check: non-empty)`

**Default:**

```nix
null
```

**Example:**

```nix
"root-partition"
```

**Declared in:** [nixos/modules/tasks/filesystems.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/filesystems.nix)

## `fileSystems.<name>.mountPoint`

Location where the file system will be mounted.

This is called `mountpoint` in [`mount(8)`](https://man.archlinux.org/man/mount.8) and `fs_file` in [`fstab(5)`](https://man.archlinux.org/man/fstab.5)

**Type:** `string (with check: non-empty without trailing slash)`

**Default:**

```nix
"‹name›"
```

**Example:**

```nix
"/mnt/usb"
```

**Declared in:** [nixos/modules/tasks/filesystems.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/filesystems.nix)

## `fileSystems.<name>.neededForBoot`

If set, this file system will be mounted in the initial ramdisk. Note that the file system will always be mounted in the initial ramdisk if its mount point is one of the following: `/`, `/nix`, `/nix/store`, `/var`, `/var/log`, `/var/lib`, `/var/lib/nixos`, `/etc`, `/usr`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/system/boot/stage-1.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/stage-1.nix)

## `fileSystems.<name>.noCheck`

Disable running fsck on this filesystem.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/tasks/filesystems.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/filesystems.nix)

## `fileSystems.<name>.options`

Options used to mount the file system.

This is called `options` in [`mount(8)`](https://man.archlinux.org/man/mount.8) and `fs_mntops` in [`fstab(5)`](https://man.archlinux.org/man/fstab.5)

Some options that can be used for all mounts are documented in [`mount(8)`](https://man.archlinux.org/man/mount.8) under `FILESYSTEM-INDEPENDENT MOUNT OPTIONS`.

Options that systemd understands are documented in [`systemd.mount(5)`](https://www.freedesktop.org/software/systemd/man/systemd.mount.html) under `FSTAB`.

Each filesystem supports additional options, see the docs for that filesystem.

**Type:** `non-empty (list of string (with check: non-empty))`

**Default:**

```nix
[
  "defaults"
]
```

**Example:**

```nix
[
  "data=journal"
]
```

**Declared in:** [nixos/modules/tasks/filesystems.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/filesystems.nix)

## `fileSystems.<name>.overlay.lowerdir`

The list of path(s) to the lowerdir(s).

To create a writable overlay, you MUST provide an `upperdir` and a `workdir`.

You can create a read-only overlay when you provide multiple (at least 2!) lowerdirs and neither an `upperdir` nor a `workdir`.

**Type:** `null or (non-empty (list of (string or path in the Nix store)))`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/tasks/filesystems/overlayfs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/filesystems/overlayfs.nix)

## `fileSystems.<name>.overlay.upperdir`

The path to the upperdir.

If this is null, a read-only overlay is created using the lowerdir.

If the filesystem is `neededForBoot`, this will be prefixed with `/sysroot`, unless `useStage1BaseDirectories` is set to `true`.

If you set this to some value you MUST also set `workdir`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/tasks/filesystems/overlayfs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/filesystems/overlayfs.nix)

## `fileSystems.<name>.overlay.useStage1BaseDirectories`

If enabled, `lowerdir`, `upperdir` and `workdir` will be prefixed with `/sysroot`.

Disabling this can be useful to create an overlay over directories which aren't on the real root.

Disabling this does not work with the scripted (i.e. non-systemd) initrd.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/tasks/filesystems/overlayfs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/filesystems/overlayfs.nix)

## `fileSystems.<name>.overlay.workdir`

The path to the workdir.

If the filesystem is `neededForBoot`, this will be prefixed with `/sysroot`, unless `useStage1BaseDirectories` is set to `true`.

This MUST be set if you set `upperdir`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/tasks/filesystems/overlayfs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/filesystems/overlayfs.nix)

## `fileSystems.<name>.stratis.poolUuid`

UUID of the stratis pool that the fs is located in

This is only relevant if you are using [stratis](https://stratis-storage.github.io/).

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"04c68063-90a5-4235-b9dd-6180098a20d9"
```

**Declared in:** [nixos/modules/tasks/filesystems.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/filesystems.nix)
