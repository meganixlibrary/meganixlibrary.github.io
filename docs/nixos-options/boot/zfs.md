---
title: "boot.zfs"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=boot.zfs"
license: "MIT"
options: 17
---

# boot.zfs

## `boot.zfs.enabled`

True if ZFS filesystem support is enabled

**Type:** `boolean` (read only)

**Default:**

`true` if ZFS filesystem support is enabled

**Declared in:** [nixos/modules/tasks/filesystems/zfs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/filesystems/zfs.nix)

## `boot.zfs.package`

Configured ZFS userland tools package.

**Type:** `package`

**Default:**

```nix
pkgs.zfs
```

**Declared in:** [nixos/modules/tasks/filesystems/zfs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/filesystems/zfs.nix)

## `boot.zfs.devNodes`

Name of directory from which to import ZFS device, this is passed to `zpool import` as the value of the `-d` option.

For guidance on choosing this value, see [the ZFS documentation](https://openzfs.github.io/openzfs-docs/Project%20and%20Community/FAQ.html#selecting-dev-names-when-creating-a-pool-linux).

**Type:** `absolute path`

**Default:**

```nix
"/dev/disk/by-id"
```

**Declared in:** [nixos/modules/tasks/filesystems/zfs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/filesystems/zfs.nix)

## `boot.zfs.extraPools`

Name or GUID of extra ZFS pools that you wish to import during boot.

Usually this is not necessary. Instead, you should set the mountpoint property of ZFS filesystems to `legacy` and add the ZFS filesystems to NixOS's [`fileSystems`](../fileSystems.md#filesystems-1) option, which makes NixOS automatically import the associated pool.

However, in some cases (e.g. if you have many filesystems) it may be preferable to exclusively use ZFS commands to manage filesystems. If so, since NixOS/systemd will not be managing those filesystems, you will need to specify the ZFS pool here so that NixOS automatically imports it on every boot.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "tank"
  "data"
]
```

**Declared in:** [nixos/modules/tasks/filesystems/zfs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/filesystems/zfs.nix)

## `boot.zfs.forceImportAll`

Forcibly import all ZFS pool(s).

It is highly recommended to keep this option disabled as it bypasses ZFS safeguard that protect your pools.

See [`boot.zfs.forceImportRoot`](#bootzfsforceimportroot) for details.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/tasks/filesystems/zfs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/filesystems/zfs.nix)

## `boot.zfs.forceImportRoot`

Forcibly import the ZFS root pool(s) during early boot.

It is highly recommended to keep this option disabled as it bypasses ZFS safeguard that protect your pools.

If NixOS fails to boot because it cannot import the root pool, you should boot with the `zfs_force=1` option as a kernel parameter (e.g. by manually editing the kernel params via your bootloader). You should only need to do this after unclean shutdowns.

**Type:** `boolean`

**Default:**

```nix
lib.versionOlder config.system.stateVersion "26.11"
```

**Declared in:** [nixos/modules/tasks/filesystems/zfs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/filesystems/zfs.nix)

## `boot.zfs.passwordTimeout`

Timeout in seconds to wait for password entry for decrypt at boot.

Defaults to 0, which waits forever.

**Type:** `signed integer`

**Default:**

```nix
0
```

**Declared in:** [nixos/modules/tasks/filesystems/zfs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/filesystems/zfs.nix)

## `boot.zfs.pools`

Configuration for individual pools to override global defaults.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/tasks/filesystems/zfs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/filesystems/zfs.nix)

## `boot.zfs.pools.<name>.devNodes`

Name of directory from which to import ZFS device, this is passed to `zpool import` as the value of the `-d` option.

For guidance on choosing this value, see [the ZFS documentation](https://openzfs.github.io/openzfs-docs/Project%20and%20Community/FAQ.html#selecting-dev-names-when-creating-a-pool-linux).

**Type:** `absolute path`

**Default:**

```nix
"config.boot.zfs.devNodes"
```

**Declared in:** [nixos/modules/tasks/filesystems/zfs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/filesystems/zfs.nix)

## `boot.zfs.removeLinuxDRM`

Patch the kernel to change symbols needed by ZFS from EXPORT_SYMBOL_GPL to EXPORT_SYMBOL.

Currently has no effect, but may again in future if a kernel update breaks ZFS due to symbols being newly changed to GPL.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/tasks/filesystems/zfs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/filesystems/zfs.nix)

## `boot.zfs.requestEncryptionCredentials`

If true on import encryption keys or passwords for all encrypted datasets are requested. To only decrypt selected datasets supply a list of dataset names instead. For root pools the encryption key can be supplied via both an interactive prompt (keylocation=prompt) and from a file (keylocation=file://).

**Type:** `boolean or list of string`

**Default:**

```nix
true
```

**Example:**

```nix
[
  "tank"
  "data"
]
```

**Declared in:** [nixos/modules/tasks/filesystems/zfs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/filesystems/zfs.nix)

## `boot.zfs.tzpfms.enable`

Whether to enable TPM-backed ZFS encryption using tzpfms. Supports both TPM 2.0 & TPM 1.x. .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/system/boot/tzpfms.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/tzpfms.nix)

## `boot.zfs.tzpfms.package`

The tzpfms package to use.

**Type:** `package`

**Default:**

```nix
pkgs.tzpfms
```

**Declared in:** [nixos/modules/system/boot/tzpfms.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/tzpfms.nix)

## `boot.zfs.tzpfms.backends`

TPM backends to include in for tzpfms.

**Type:** `non-empty (list of (one of "TPM2", "TPM1.X"))`

**Default:**

```nix
[
  "TPM2"
]
```

**Declared in:** [nixos/modules/system/boot/tzpfms.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/tzpfms.nix)

## `boot.zfs.tzpfms.datasets`

Explicit list of ZFS datasets to unlock with TPM at boot.

**Type:** `non-empty (list of string)`

**Example:**

```nix
[
  "tank/root"
  "tank/var"
]
```

**Declared in:** [nixos/modules/system/boot/tzpfms.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/tzpfms.nix)

## `boot.zfs.unsafeAllowHibernation`

Allow hibernation (suspend to disk) support. This is generally considered **UNSAFE**, is not well supported by openzfs, and could lead to corruption and data loss.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/tasks/filesystems/zfs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/filesystems/zfs.nix)

## `boot.zfs.useKeyringForCredentials`

Whether to enable Uses the kernel keyring for encryption credentials with keyname=zfs-\<poolname>.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/tasks/filesystems/zfs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/filesystems/zfs.nix)
