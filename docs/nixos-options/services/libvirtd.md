---
title: "services.libvirtd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.libvirtd"
license: "MIT"
options: 6
---

# services.libvirtd

## `services.libvirtd.autoSnapshot.enable`

Whether to enable LibVirt VM snapshots.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/backup/libvirtd-autosnapshot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/libvirtd-autosnapshot.nix)

## `services.libvirtd.autoSnapshot.calendar`

When to create snapshots (systemd calendar format). Default is 4:15 AM.

**Type:** `string`

**Default:**

```nix
"04:15:00"
```

**Declared in:** [nixos/modules/services/backup/libvirtd-autosnapshot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/libvirtd-autosnapshot.nix)

## `services.libvirtd.autoSnapshot.keep`

Default number of snapshots to keep for VMs that don't specify a keep value.

**Type:** `signed integer`

**Default:**

```nix
2
```

**Declared in:** [nixos/modules/services/backup/libvirtd-autosnapshot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/libvirtd-autosnapshot.nix)

## `services.libvirtd.autoSnapshot.prefix`

Prefix for automatic snapshot names. This is used to identify and manage automatic snapshots separately from manual ones.

**Type:** `string`

**Default:**

```nix
"autosnap"
```

**Declared in:** [nixos/modules/services/backup/libvirtd-autosnapshot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/libvirtd-autosnapshot.nix)

## `services.libvirtd.autoSnapshot.snapshotType`

Type of snapshot to create (internal or external).

**Type:** `one of "internal", "external"`

**Default:**

```nix
"internal"
```

**Declared in:** [nixos/modules/services/backup/libvirtd-autosnapshot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/libvirtd-autosnapshot.nix)

## `services.libvirtd.autoSnapshot.vms`

If specified only the list of VMs will be snapshotted else all existing one. Each entry can be either:

- A string (VM name, uses default settings)
- An attribute set with VM configuration

**Type:** `null or (list of (string or (submodule)))`

**Default:**

```nix
null
```

**Example:**

```nix
[
  "myvm1"              # Uses defaults
  {
    name = "myvm2";
    keep = 30;         # Override retention
  }
]
```

**Declared in:** [nixos/modules/services/backup/libvirtd-autosnapshot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/backup/libvirtd-autosnapshot.nix)
