---
title: "services.cato-client"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.cato-client"
license: "MIT"
options: 2
---

# services.cato-client

## `services.cato-client.enable`

Whether to enable cato-client service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/cato-client.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cato-client.nix)

## `services.cato-client.package`

The cato-client package to use.

**Type:** `package`

**Default:**

```nix
pkgs.cato-client
```

**Declared in:** [nixos/modules/services/networking/cato-client.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cato-client.nix)
