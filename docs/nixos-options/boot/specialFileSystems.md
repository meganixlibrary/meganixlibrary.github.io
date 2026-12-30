---
title: "boot.specialFileSystems"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=boot.specialFileSystems"
license: "MIT"
options: 7
---

# boot.specialFileSystems

## `boot.specialFileSystems.<name>.enable`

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

## `boot.specialFileSystems.<name>.depends`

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

## `boot.specialFileSystems.<name>.device`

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

## `boot.specialFileSystems.<name>.fsType`

Type of the file system.

This is the `fstype` passed to `-t` in the [`mount(8)`](https://man.archlinux.org/man/mount.8) command, and is called `fs_vfstype` in [`fstab(5)`](https://man.archlinux.org/man/fstab.5).

**Type:** `string (with check: non-empty)`

**Example:**

```nix
"ext3"
```

**Declared in:** [nixos/modules/tasks/filesystems.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/filesystems.nix)

## `boot.specialFileSystems.<name>.mountPoint`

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

## `boot.specialFileSystems.<name>.options`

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

## `boot.specialFileSystems.<name>.stratis.poolUuid`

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
