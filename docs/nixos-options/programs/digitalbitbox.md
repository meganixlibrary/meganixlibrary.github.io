---
title: "programs.digitalbitbox"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.digitalbitbox"
license: "MIT"
options: 2
---

# programs.digitalbitbox

## `programs.digitalbitbox.enable`

Installs the Digital Bitbox application and enables the complementary hardware module.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/programs/digitalbitbox/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/digitalbitbox/default.nix)

## `programs.digitalbitbox.package`

The digitalbitbox package to use. This can be used to install a package with udev rules that differ from the defaults.

**Type:** `package`

**Default:**

```nix
pkgs.digitalbitbox
```

**Declared in:** [nixos/modules/programs/digitalbitbox/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/digitalbitbox/default.nix)
