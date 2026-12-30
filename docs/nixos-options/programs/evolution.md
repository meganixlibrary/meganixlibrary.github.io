---
title: "programs.evolution"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.evolution"
license: "MIT"
options: 2
---

# programs.evolution

## `programs.evolution.enable`

Whether to enable Evolution, a Personal information management application that provides integrated mail, calendaring and address book functionality.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/desktops/gnome/evolution-data-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/gnome/evolution-data-server.nix)

## `programs.evolution.plugins`

Plugins for Evolution.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ pkgs.evolution-ews ]
```

**Declared in:** [nixos/modules/services/desktops/gnome/evolution-data-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/gnome/evolution-data-server.nix)
