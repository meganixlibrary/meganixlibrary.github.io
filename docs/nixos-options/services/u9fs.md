---
title: "services.u9fs"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.u9fs"
license: "MIT"
options: 4
---

# services.u9fs

## `services.u9fs.enable`

Whether to run the u9fs 9P server for Unix.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/network-filesystems/u9fs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/u9fs.nix)

## `services.u9fs.extraArgs`

Extra arguments to pass on invocation, see `man 4 u9fs`

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"-a none"
```

**Declared in:** [nixos/modules/services/network-filesystems/u9fs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/u9fs.nix)

## `services.u9fs.listenStreams`

Sockets to listen for clients on. See `man 5 systemd.socket` for socket syntax.

**Type:** `list of string`

**Default:**

```nix
[
  "564"
]
```

**Example:**

```nix
[
  "192.168.16.1:564"
]
```

**Declared in:** [nixos/modules/services/network-filesystems/u9fs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/u9fs.nix)

## `services.u9fs.user`

User to run u9fs under.

**Type:** `string`

**Default:**

```nix
"nobody"
```

**Declared in:** [nixos/modules/services/network-filesystems/u9fs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/u9fs.nix)
