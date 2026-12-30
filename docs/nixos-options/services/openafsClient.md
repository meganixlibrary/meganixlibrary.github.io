---
title: "services.openafsClient"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.openafsClient"
license: "MIT"
options: 20
---

# services.openafsClient

## `services.openafsClient.enable`

Whether to enable the OpenAFS client.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/network-filesystems/openafs/client.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/openafs/client.nix)

## `services.openafsClient.packages.module`

OpenAFS kernel module package. MUST match the userland package!

**Type:** `package`

**Default:**

```nix
config.boot.kernelPackages.openafs
```

**Declared in:** [nixos/modules/services/network-filesystems/openafs/client.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/openafs/client.nix)

## `services.openafsClient.packages.programs`

OpenAFS programs package. MUST match the kernel module package!

**Type:** `package`

**Default:**

```nix
getBin pkgs.openafs
```

**Declared in:** [nixos/modules/services/network-filesystems/openafs/client.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/openafs/client.nix)

## `services.openafsClient.afsdb`

Resolve cells via AFSDB DNS records.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/network-filesystems/openafs/client.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/openafs/client.nix)

## `services.openafsClient.cache.blocks`

Cache size in 1KB blocks.

**Type:** `signed integer`

**Default:**

```nix
100000
```

**Declared in:** [nixos/modules/services/network-filesystems/openafs/client.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/openafs/client.nix)

## `services.openafsClient.cache.chunksize`

Size of each cache chunk given in powers of 2. `0` resets the chunk size to its default values (13 (8 KB) for memcache, 18-20 (256 KB to 1 MB) for diskcache). Maximum value is 30. Important performance parameter. Set to higher values when dealing with large files.

**Type:** `integer between 0 and 30 (both inclusive)`

**Default:**

```nix
0
```

**Declared in:** [nixos/modules/services/network-filesystems/openafs/client.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/openafs/client.nix)

## `services.openafsClient.cache.directory`

Cache directory.

**Type:** `string`

**Default:**

```nix
"/var/cache/openafs"
```

**Declared in:** [nixos/modules/services/network-filesystems/openafs/client.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/openafs/client.nix)

## `services.openafsClient.cache.diskless`

Use in-memory cache for diskless machines. Has no real performance benefit anymore.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/network-filesystems/openafs/client.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/openafs/client.nix)

## `services.openafsClient.cellName`

Cell name.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"grand.central.org"
```

**Declared in:** [nixos/modules/services/network-filesystems/openafs/client.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/openafs/client.nix)

## `services.openafsClient.cellServDB`

This cell's database server records, added to the global CellServDB. See `CellServDB(5)` man page for syntax. Ignored when `afsdb` is set to `true`.

**Type:** `(attribute set of list of (submodule)) or (list of anything) convertible to it`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "dns.fqdn.org" = [
    {
      dnsname = "first.afsdb.server.dns.fqdn.org";
      ip = "1.2.3.4";
    }
    {
      dnsname = "second.afsdb.server.dns.fqdn.org";
      ip = "2.3.4.5";
    }
  ];
}
```

**Declared in:** [nixos/modules/services/network-filesystems/openafs/client.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/openafs/client.nix)

## `services.openafsClient.cellServDB.<name>.*.dnsname`

DNS full-qualified domain name of a database server

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"afs.example.org"
```

**Declared in:** [nixos/modules/services/network-filesystems/openafs/client.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/openafs/client.nix)

## `services.openafsClient.cellServDB.<name>.*.ip`

IP Address of a database server

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"1.2.3.4"
```

**Declared in:** [nixos/modules/services/network-filesystems/openafs/client.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/openafs/client.nix)

## `services.openafsClient.crypt`

Whether to enable (weak) protocol encryption.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/network-filesystems/openafs/client.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/openafs/client.nix)

## `services.openafsClient.daemons`

Number of daemons to serve user requests. Numbers higher than 6 usually do no increase performance. Default is sufficient for up to five concurrent users.

**Type:** `signed integer`

**Default:**

```nix
2
```

**Declared in:** [nixos/modules/services/network-filesystems/openafs/client.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/openafs/client.nix)

## `services.openafsClient.fakestat`

Return fake data on stat() calls. If `true`, always do so. If `false`, only do so for cross-cell mounts (as these are potentially expensive).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/network-filesystems/openafs/client.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/openafs/client.nix)

## `services.openafsClient.globalCellServDBFile`

Global CellServDB file to be deployed. Set to `null` to only deploy the cells in `cellServDB`. Any cells defined in `cellServDB` will override cells in the global file.

**Type:** `null or path in the Nix store`

**Default:**

```nix
pkgs.openafs.cellservdb
```

**Example:**

```nix
./CellServDB
```

**Declared in:** [nixos/modules/services/network-filesystems/openafs/client.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/openafs/client.nix)

## `services.openafsClient.inumcalc`

Inode calculation method. `compat` is computationally less expensive, but `md5` greatly reduces the likelihood of inode collisions in larger scenarios involving multiple cells mounted into one AFS space.

**Type:** `string matching the pattern compat|md5`

**Default:**

```nix
"compat"
```

**Declared in:** [nixos/modules/services/network-filesystems/openafs/client.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/openafs/client.nix)

## `services.openafsClient.mountPoint`

Mountpoint of the AFS file tree, conventionally `/afs`. When set to a different value, only cross-cells that use the same value can be accessed.

**Type:** `string`

**Default:**

```nix
"/afs"
```

**Declared in:** [nixos/modules/services/network-filesystems/openafs/client.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/openafs/client.nix)

## `services.openafsClient.sparse`

Minimal cell list in /afs.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/network-filesystems/openafs/client.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/openafs/client.nix)

## `services.openafsClient.startDisconnected`

Start up in disconnected mode. You need to execute `fs disco online` (as root) to switch to connected mode. Useful for roaming devices.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/network-filesystems/openafs/client.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/openafs/client.nix)
