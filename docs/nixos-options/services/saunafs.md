---
title: "services.saunafs"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.saunafs"
license: "MIT"
options: 16
---

# services.saunafs

## `services.saunafs.chunkserver.enable`

Whether to enable Saunafs chunkserver daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/network-filesystems/saunafs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/saunafs.nix)

## `services.saunafs.chunkserver.hdds`

Mount points to be used by chunkserver for storage (see `sfshdd.cfg(5)`).

Note, that these mount points must writeable by the user defined by the saunafs user.

**Type:** `list of string`

**Default:**

```nix
null
```

**Example:**

```nix
[ "/mnt/hdd1" ];
```

**Declared in:** [nixos/modules/services/network-filesystems/saunafs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/saunafs.nix)

## `services.saunafs.chunkserver.openFirewall`

Whether to automatically open the necessary ports in the firewall.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/network-filesystems/saunafs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/saunafs.nix)

## `services.saunafs.chunkserver.settings`

Contents of chunkserver config file (see `sfschunkserver.cfg(5)`).

**Type:** `open submodule of attribute set of (Flat key-value file)`

**Declared in:** [nixos/modules/services/network-filesystems/saunafs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/saunafs.nix)

## `services.saunafs.chunkserver.settings.DATA_PATH`

Directory for chunck meta data

**Type:** `string`

**Default:**

```nix
"/var/lib/saunafs/chunkserver"
```

**Declared in:** [nixos/modules/services/network-filesystems/saunafs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/saunafs.nix)

## `services.saunafs.client.enable`

Whether to enable Saunafs client.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/network-filesystems/saunafs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/saunafs.nix)

## `services.saunafs.master.enable`

Enable Saunafs master daemon.

You need to run `sfsmaster-init` on a freshly installed master server to initialize the `DATA_PATH` directory.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/network-filesystems/saunafs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/saunafs.nix)

## `services.saunafs.master.exports`

Paths to exports file (see `sfsexports.cfg(5)`).

**Type:** `list of string`

**Default:**

```nix
null
```

**Example:**

```nix
[ "* / rw,alldirs,admin,maproot=0:0" ];
```

**Declared in:** [nixos/modules/services/network-filesystems/saunafs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/saunafs.nix)

## `services.saunafs.master.openFirewall`

Whether to automatically open the necessary ports in the firewall.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/network-filesystems/saunafs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/saunafs.nix)

## `services.saunafs.master.settings`

Contents of config file (`sfsmaster.cfg(5)`).

**Type:** `open submodule of attribute set of (Flat key-value file)`

**Declared in:** [nixos/modules/services/network-filesystems/saunafs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/saunafs.nix)

## `services.saunafs.master.settings.DATA_PATH`

Data storage directory.

**Type:** `string`

**Default:**

```nix
"/var/lib/saunafs/master"
```

**Declared in:** [nixos/modules/services/network-filesystems/saunafs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/saunafs.nix)

## `services.saunafs.masterHost`

IP or hostname name of master host.

**Type:** `string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/network-filesystems/saunafs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/saunafs.nix)

## `services.saunafs.metalogger.enable`

Whether to enable Saunafs metalogger daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/network-filesystems/saunafs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/saunafs.nix)

## `services.saunafs.metalogger.settings`

Contents of metalogger config file (see `sfsmetalogger.cfg(5)`).

**Type:** `open submodule of attribute set of (Flat key-value file)`

**Declared in:** [nixos/modules/services/network-filesystems/saunafs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/saunafs.nix)

## `services.saunafs.metalogger.settings.DATA_PATH`

Data storage directory

**Type:** `string`

**Default:**

```nix
"/var/lib/saunafs/metalogger"
```

**Declared in:** [nixos/modules/services/network-filesystems/saunafs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/saunafs.nix)

## `services.saunafs.sfsUser`

Run daemons as user.

**Type:** `string`

**Default:**

```nix
"saunafs"
```

**Declared in:** [nixos/modules/services/network-filesystems/saunafs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/saunafs.nix)
