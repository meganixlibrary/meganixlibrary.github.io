---
title: "services.hyphanet"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.hyphanet"
license: "MIT"
options: 2
---

# services.hyphanet

## `services.hyphanet.enable`

Whether to enable Hyphanet daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/hyphanet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/hyphanet.nix)

## `services.hyphanet.nice`

Set the nice level for the Hyphanet daemon

**Type:** `integer between -20 and 19 (both inclusive)`

**Default:**

```nix
10
```

**Declared in:** [nixos/modules/services/networking/hyphanet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/hyphanet.nix)
