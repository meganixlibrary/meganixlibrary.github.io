---
title: "systemd.shutdownRamfs"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=systemd.shutdownRamfs"
license: "MIT"
options: 14
---

# systemd.shutdownRamfs

## `systemd.shutdownRamfs.enable`

Whether to enable pivoting back to an initramfs for shutdown.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/system/boot/systemd/shutdown.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/shutdown.nix)

## `systemd.shutdownRamfs.contents`

Set of files that have to be linked into the shutdown ramfs

**Type:** `attribute set of (submodule)`

**Example:**

```nix
{
  "/lib/systemd/system-shutdown/zpool-sync-shutdown".source = writeShellScript "zpool" "exec ${zfs}/bin/zpool sync"
}
```

**Declared in:** [nixos/modules/system/boot/systemd/shutdown.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/shutdown.nix)

## `systemd.shutdownRamfs.contents.<name>.enable`

Whether to enable copying of this file and symlinking it.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/system/boot/systemd/shutdown.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/shutdown.nix)

## `systemd.shutdownRamfs.contents.<name>.dlopen.features`

Features to enable via dlopen ELF notes. These will be in addition to anything included via 'usePriority', regardless of their priority.

**Type:** `list of (optionally newline-terminated) single-line string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd/shutdown.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/shutdown.nix)

## `systemd.shutdownRamfs.contents.<name>.dlopen.usePriority`

Priority of dlopen ELF notes to include. "required" is minimal, "recommended" includes "required", and "suggested" includes "recommended".

See: <https://systemd.io/ELF_DLOPEN_METADATA/>

**Type:** `one of "required", "recommended", "suggested"`

**Default:**

```nix
"recommended"
```

**Declared in:** [nixos/modules/system/boot/systemd/shutdown.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/shutdown.nix)

## `systemd.shutdownRamfs.contents.<name>.source`

Path of the source file.

**Type:** `absolute path`

**Declared in:** [nixos/modules/system/boot/systemd/shutdown.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/shutdown.nix)

## `systemd.shutdownRamfs.contents.<name>.target`

Path of the symlink.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/system/boot/systemd/shutdown.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/shutdown.nix)

## `systemd.shutdownRamfs.contents.<name>.text`

Text of the file.

**Type:** `null or strings concatenated with "\n"`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/system/boot/systemd/shutdown.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/shutdown.nix)

## `systemd.shutdownRamfs.storePaths`

Store paths to copy into the shutdown ramfs as well.

**Type:** `list of ((submodule) or ((optionally newline-terminated) single-line string or package) convertible to it)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd/shutdown.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/shutdown.nix)

## `systemd.shutdownRamfs.storePaths.*.enable`

Whether to enable copying of this file and symlinking it.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/system/boot/systemd/shutdown.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/shutdown.nix)

## `systemd.shutdownRamfs.storePaths.*.dlopen.features`

Features to enable via dlopen ELF notes. These will be in addition to anything included via 'usePriority', regardless of their priority.

**Type:** `list of (optionally newline-terminated) single-line string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd/shutdown.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/shutdown.nix)

## `systemd.shutdownRamfs.storePaths.*.dlopen.usePriority`

Priority of dlopen ELF notes to include. "required" is minimal, "recommended" includes "required", and "suggested" includes "recommended".

See: <https://systemd.io/ELF_DLOPEN_METADATA/>

**Type:** `one of "required", "recommended", "suggested"`

**Default:**

```nix
"recommended"
```

**Declared in:** [nixos/modules/system/boot/systemd/shutdown.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/shutdown.nix)

## `systemd.shutdownRamfs.storePaths.*.source`

Path of the source file.

**Type:** `absolute path`

**Declared in:** [nixos/modules/system/boot/systemd/shutdown.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/shutdown.nix)

## `systemd.shutdownRamfs.storePaths.*.target`

Path of the symlink.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/system/boot/systemd/shutdown.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/shutdown.nix)
