---
title: "services.moosefs"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.moosefs"
license: "MIT"
options: 23
---

# services.moosefs

## `services.moosefs.cgiserver.enable`

Whether to enable MooseFS GUI server (mfsgui) for web interface. Warning: The GUI server interface should be properly secured from unauthorized access, as it provides full control over your MooseFS installation. .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/network-filesystems/moosefs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/moosefs.nix)

## `services.moosefs.cgiserver.openFirewall`

Whether to automatically open the web interface port.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/network-filesystems/moosefs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/moosefs.nix)

## `services.moosefs.cgiserver.settings`

GUI server configuration options.

**Type:** `open submodule of attribute set of (Flat key-value file)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/network-filesystems/moosefs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/moosefs.nix)

## `services.moosefs.cgiserver.settings.DATA_PATH`

Directory for lock files.

**Type:** `string`

**Default:**

```nix
"/var/lib/mfs"
```

**Declared in:** [nixos/modules/services/network-filesystems/moosefs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/moosefs.nix)

## `services.moosefs.cgiserver.settings.GUISERV_LISTEN_HOST`

IP address to bind GUI server to (\* means any).

**Type:** `string`

**Default:**

```nix
"*"
```

**Declared in:** [nixos/modules/services/network-filesystems/moosefs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/moosefs.nix)

## `services.moosefs.cgiserver.settings.GUISERV_LISTEN_PORT`

Port for GUI server to listen on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
9425
```

**Declared in:** [nixos/modules/services/network-filesystems/moosefs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/moosefs.nix)

## `services.moosefs.chunkserver.enable`

Whether to enable MooseFS chunkserver daemon that stores file data.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/network-filesystems/moosefs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/moosefs.nix)

## `services.moosefs.chunkserver.hdds`

Mount points used by chunkserver for data storage (see mfshdd.cfg).

**Type:** `list of string`

**Default:**

```nix
null
```

**Example:**

```nix
[
  "/mnt/hdd1"
  "/mnt/hdd2"
]
```

**Declared in:** [nixos/modules/services/network-filesystems/moosefs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/moosefs.nix)

## `services.moosefs.chunkserver.openFirewall`

Whether to automatically open required firewall ports for chunkserver service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/network-filesystems/moosefs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/moosefs.nix)

## `services.moosefs.chunkserver.settings`

Chunkserver configuration options (mfschunkserver.cfg).

**Type:** `open submodule of attribute set of (Flat key-value file)`

**Declared in:** [nixos/modules/services/network-filesystems/moosefs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/moosefs.nix)

## `services.moosefs.chunkserver.settings.DATA_PATH`

Directory for lock files and other runtime data.

**Type:** `string`

**Default:**

```nix
"/var/lib/mfs"
```

**Declared in:** [nixos/modules/services/network-filesystems/moosefs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/moosefs.nix)

## `services.moosefs.client.enable`

Whether to enable MooseFS client.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/network-filesystems/moosefs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/moosefs.nix)

## `services.moosefs.master.enable`

Enable MooseFS master daemon. The master server coordinates all MooseFS operations and stores metadata.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/network-filesystems/moosefs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/moosefs.nix)

## `services.moosefs.master.autoInit`

Whether to automatically initialize the master's metadata directory on first run. Use with caution.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/network-filesystems/moosefs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/moosefs.nix)

## `services.moosefs.master.exports`

Export definitions for MooseFS (see mfsexports.cfg).

**Type:** `list of string`

**Default:**

```nix
null
```

**Example:**

```nix
[
  "* / rw,alldirs,admin,maproot=0:0"
  "* . rw"
]
```

**Declared in:** [nixos/modules/services/network-filesystems/moosefs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/moosefs.nix)

## `services.moosefs.master.openFirewall`

Whether to automatically open required firewall ports for master service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/network-filesystems/moosefs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/moosefs.nix)

## `services.moosefs.master.settings`

Master configuration options (mfsmaster.cfg).

**Type:** `open submodule of attribute set of (Flat key-value file)`

**Declared in:** [nixos/modules/services/network-filesystems/moosefs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/moosefs.nix)

## `services.moosefs.master.settings.DATA_PATH`

Directory for storing master metadata.

**Type:** `string`

**Default:**

```nix
"/var/lib/mfs"
```

**Declared in:** [nixos/modules/services/network-filesystems/moosefs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/moosefs.nix)

## `services.moosefs.masterHost`

IP or DNS name of the MooseFS master server.

**Type:** `string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/network-filesystems/moosefs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/moosefs.nix)

## `services.moosefs.metalogger.enable`

Whether to enable MooseFS metalogger daemon that maintains a backup copy of the master's metadata.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/network-filesystems/moosefs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/moosefs.nix)

## `services.moosefs.metalogger.settings`

Metalogger configuration options (mfsmetalogger.cfg).

**Type:** `open submodule of attribute set of (Flat key-value file)`

**Declared in:** [nixos/modules/services/network-filesystems/moosefs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/moosefs.nix)

## `services.moosefs.metalogger.settings.DATA_PATH`

Directory for storing metalogger data.

**Type:** `string`

**Default:**

```nix
"/var/lib/mfs"
```

**Declared in:** [nixos/modules/services/network-filesystems/moosefs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/moosefs.nix)

## `services.moosefs.runAsUser`

Run daemons as moosefs user instead of root for better security.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/network-filesystems/moosefs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/moosefs.nix)
