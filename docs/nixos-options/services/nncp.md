---
title: "services.nncp"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.nncp"
license: "MIT"
options: 6
---

# services.nncp

## `services.nncp.caller.enable`

Whether to enable cron'ed NNCP TCP daemon caller. The daemon will take configuration from [`programs.nncp.settings`](../programs/nncp.md#programsnncpsettings) .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/nncp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nncp.nix)

## `services.nncp.caller.extraArgs`

Extra command-line arguments to pass to caller.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "-autotoss"
]
```

**Declared in:** [nixos/modules/services/networking/nncp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nncp.nix)

## `services.nncp.daemon.enable`

Whether to enable NNCP TCP synronization daemon. The daemon will take configuration from [`programs.nncp.settings`](../programs/nncp.md#programsnncpsettings) .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/nncp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nncp.nix)

## `services.nncp.daemon.extraArgs`

Extra command-line arguments to pass to daemon.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "-autotoss"
]
```

**Declared in:** [nixos/modules/services/networking/nncp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nncp.nix)

## `services.nncp.daemon.socketActivation.enable`

Whether to enable socket activation for nncp-daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/nncp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nncp.nix)

## `services.nncp.daemon.socketActivation.listenStreams`

TCP sockets to bind to. See [`systemd.sockets.<name>.listenStreams`](../systemd/sockets.md#systemdsocketsnamelistenstreams).

**Type:** `list of string`

**Default:**

```nix
[
  "5400"
]
```

**Declared in:** [nixos/modules/services/networking/nncp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nncp.nix)
