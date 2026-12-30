---
title: "services.tigerbeetle"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.tigerbeetle"
license: "MIT"
options: 7
---

# services.tigerbeetle

## `services.tigerbeetle.enable`

Whether to enable TigerBeetle server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/databases/tigerbeetle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/tigerbeetle.nix)

## `services.tigerbeetle.package`

The tigerbeetle package to use.

**Type:** `package`

**Default:**

```nix
pkgs.tigerbeetle
```

**Declared in:** [nixos/modules/services/databases/tigerbeetle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/tigerbeetle.nix)

## `services.tigerbeetle.addresses`

The addresses of all replicas in the cluster. This should be a list of IPv4/IPv6 addresses with port numbers. Either the address or port number (but not both) may be omitted, in which case a default of 127.0.0.1 or 3001 will be used. The first address in the list corresponds to the address for replica 0, the second address for replica 1, and so on.

**Type:** `list of non-empty string`

**Default:**

```nix
[
  "3001"
]
```

**Declared in:** [nixos/modules/services/databases/tigerbeetle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/tigerbeetle.nix)

## `services.tigerbeetle.cacheGridSize`

The grid cache size. The grid cache acts like a page cache for TigerBeetle. It is recommended to set this as large as possible.

**Type:** `string matching the pattern [0-9]+(K|M|G)iB`

**Default:**

```nix
"1GiB"
```

**Declared in:** [nixos/modules/services/databases/tigerbeetle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/tigerbeetle.nix)

## `services.tigerbeetle.clusterId`

The 128-bit cluster ID used to create the replica data file (if needed). Since Nix only supports integers up to 64 bits, you need to pass a string to this if the cluster ID can't fit in 64 bits. Otherwise, you can pass the cluster ID as either an integer or a string.

**Type:** `unsigned integer, meaning >=0, or string matching the pattern [0-9]+`

**Default:**

```nix
0
```

**Declared in:** [nixos/modules/services/databases/tigerbeetle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/tigerbeetle.nix)

## `services.tigerbeetle.replicaCount`

The number of replicas participating in replication of the cluster.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
1
```

**Declared in:** [nixos/modules/services/databases/tigerbeetle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/tigerbeetle.nix)

## `services.tigerbeetle.replicaIndex`

The index (starting at 0) of the replica in the cluster.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
0
```

**Declared in:** [nixos/modules/services/databases/tigerbeetle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/tigerbeetle.nix)
