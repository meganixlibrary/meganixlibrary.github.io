---
title: "services.netclient"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.netclient"
license: "MIT"
options: 2
---

# services.netclient

## `services.netclient.enable`

Whether to enable Netclient Daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/netclient.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netclient.nix)

## `services.netclient.package`

The netclient package to use.

**Type:** `package`

**Default:**

```nix
pkgs.netclient
```

**Declared in:** [nixos/modules/services/networking/netclient.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/netclient.nix)
