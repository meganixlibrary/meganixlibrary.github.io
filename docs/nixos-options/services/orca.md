---
title: "services.orca"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.orca"
license: "MIT"
options: 2
---

# services.orca

## `services.orca.enable`

Whether to enable Orca screen reader.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/accessibility/orca.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/accessibility/orca.nix)

## `services.orca.package`

The orca package to use.

**Type:** `package`

**Default:**

```nix
pkgs.orca
```

**Declared in:** [nixos/modules/services/accessibility/orca.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/accessibility/orca.nix)
