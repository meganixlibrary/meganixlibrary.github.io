---
title: "services.corosync"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.corosync"
license: "MIT"
options: 8
---

# services.corosync

## `services.corosync.enable`

Whether to enable corosync.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/cluster/corosync/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/corosync/default.nix)

## `services.corosync.package`

The corosync package to use.

**Type:** `package`

**Default:**

```nix
pkgs.corosync
```

**Declared in:** [nixos/modules/services/cluster/corosync/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/corosync/default.nix)

## `services.corosync.clusterName`

Name of the corosync cluster.

**Type:** `string`

**Default:**

```nix
"nixcluster"
```

**Declared in:** [nixos/modules/services/cluster/corosync/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/corosync/default.nix)

## `services.corosync.extraOptions`

Additional options with which to start corosync.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/cluster/corosync/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/corosync/default.nix)

## `services.corosync.nodelist`

Corosync nodelist: all cluster members.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/cluster/corosync/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/corosync/default.nix)

## `services.corosync.nodelist.*.name`

Node name

**Type:** `string`

**Declared in:** [nixos/modules/services/cluster/corosync/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/corosync/default.nix)

## `services.corosync.nodelist.*.nodeid`

Node ID number

**Type:** `signed integer`

**Declared in:** [nixos/modules/services/cluster/corosync/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/corosync/default.nix)

## `services.corosync.nodelist.*.ring_addrs`

List of addresses, one for each ring.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/cluster/corosync/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/corosync/default.nix)
