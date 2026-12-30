---
title: "services.nfs"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.nfs"
license: "MIT"
options: 12
---

# services.nfs

## `services.nfs.extraConfig`

Extra nfs-utils configuration.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/tasks/filesystems/nfs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/filesystems/nfs.nix)

## `services.nfs.idmapd.settings`

libnfsidmap configuration. Refer to <https://linux.die.net/man/5/idmapd.conf> for details.

**Type:** `attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  Translation = {
    GSS-Methods = "static,nsswitch";
  };
  Static = {
    "root/hostname.domain.com@REALM.COM" = "root";
  };
}
```

**Declared in:** [nixos/modules/tasks/filesystems/nfs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/filesystems/nfs.nix)

## `services.nfs.server.enable`

Whether to enable the kernel's NFS server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/network-filesystems/nfsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/nfsd.nix)

## `services.nfs.server.createMountPoints`

Whether to create the mount points in the exports file at startup time.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/network-filesystems/nfsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/nfsd.nix)

## `services.nfs.server.exports`

Contents of the /etc/exports file. See `exports(5)` for the format.

**Type:** `strings concatenated with "\n" or (attribute set of attribute set of list of string) convertible to it`

**Default:**

```nix
""
```

**Example:**

```nix
{
  "/home/joe" = {
    pc001 = [
      "rw"
      "all_squash"
      "anonuid=150"
      "anongid=100"
    ];
  };
  "/usr" = {
    "*.local.domain" = [
      "ro"
    ];
    "@trusted" = [
      "rw"
    ];
  };
}
```

**Declared in:** [nixos/modules/services/network-filesystems/nfsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/nfsd.nix)

## `services.nfs.server.extraNfsdConfig`

Extra configuration options for the \[nfsd\] section of /etc/nfs.conf.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/network-filesystems/nfsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/nfsd.nix)

## `services.nfs.server.hostName`

Hostname or address on which NFS requests will be accepted. Default is all. See the `-H` option in `nfsd(8)`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/network-filesystems/nfsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/nfsd.nix)

## `services.nfs.server.lockdPort`

Use a fixed port for the NFS lock manager kernel module (`lockd/nlockmgr`). This is useful if the NFS server is behind a firewall.

**Type:** `null or 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
null
```

**Example:**

```nix
4001
```

**Declared in:** [nixos/modules/services/network-filesystems/nfsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/nfsd.nix)

## `services.nfs.server.mountdPort`

Use fixed port for rpc.mountd, useful if server is behind firewall.

**Type:** `null or 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
null
```

**Example:**

```nix
4002
```

**Declared in:** [nixos/modules/services/network-filesystems/nfsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/nfsd.nix)

## `services.nfs.server.nproc`

Number of NFS server threads. Defaults to the recommended value of 8.

**Type:** `signed integer`

**Default:**

```nix
8
```

**Declared in:** [nixos/modules/services/network-filesystems/nfsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/nfsd.nix)

## `services.nfs.server.statdPort`

Use a fixed port for `rpc.statd`. This is useful if the NFS server is behind a firewall.

**Type:** `null or 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
null
```

**Example:**

```nix
4000
```

**Declared in:** [nixos/modules/services/network-filesystems/nfsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/nfsd.nix)

## `services.nfs.settings`

General configuration for NFS daemons and tools. See `nfs.conf(5)` and related man pages for details.

**Type:** `attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  mountd.manage-gids = true;
}
```

**Declared in:** [nixos/modules/tasks/filesystems/nfs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/filesystems/nfs.nix)
