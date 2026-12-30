---
title: "services.twingate"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.twingate"
license: "MIT"
options: 2
---

# services.twingate

## `services.twingate.enable`

Whether to enable Twingate Client daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/twingate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/twingate.nix)

## `services.twingate.package`

The twingate package to use.

**Type:** `package`

**Default:**

```nix
pkgs.twingate
```

**Declared in:** [nixos/modules/services/networking/twingate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/twingate.nix)
