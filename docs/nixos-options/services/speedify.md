---
title: "services.speedify"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.speedify"
license: "MIT"
options: 2
---

# services.speedify

## `services.speedify.enable`

This option enables Speedify daemon. This sets [`networking.firewall.checkReversePath`](../networking/firewall.md#networkingfirewallcheckreversepath) to "loose", which might be undesirable for security.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/speedify.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/speedify.nix)

## `services.speedify.package`

The speedify package to use.

**Type:** `package`

**Default:**

```nix
pkgs.speedify
```

**Declared in:** [nixos/modules/services/networking/speedify.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/speedify.nix)
