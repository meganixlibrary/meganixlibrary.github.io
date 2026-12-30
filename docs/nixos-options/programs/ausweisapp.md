---
title: "programs.ausweisapp"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.ausweisapp"
license: "MIT"
options: 2
---

# programs.ausweisapp

## `programs.ausweisapp.enable`

Whether to enable AusweisApp.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/ausweisapp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/ausweisapp.nix)

## `programs.ausweisapp.openFirewall`

Whether to open the required firewall ports for the Smartphone as Card Reader (SaC) functionality of AusweisApp.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/programs/ausweisapp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/ausweisapp.nix)
