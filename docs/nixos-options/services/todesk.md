---
title: "services.todesk"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.todesk"
license: "MIT"
options: 2
---

# services.todesk

## `services.todesk.enable`

Whether to enable ToDesk daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/todesk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/todesk.nix)

## `services.todesk.package`

The todesk package to use.

**Type:** `package`

**Default:**

```nix
pkgs.todesk
```

**Declared in:** [nixos/modules/services/monitoring/todesk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/todesk.nix)
