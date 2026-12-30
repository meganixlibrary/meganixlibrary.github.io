---
title: "programs.onlyoffice"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.onlyoffice"
license: "MIT"
options: 3
---

# programs.onlyoffice

## `programs.onlyoffice.enable`

Whether to enable ONLYOFFICE Desktop Editors, an open-source office suite.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/onlyoffice.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/onlyoffice.nix)

## `programs.onlyoffice.package`

The onlyoffice-desktopeditors package to use.

**Type:** `package`

**Default:**

```nix
pkgs.onlyoffice-desktopeditors
```

**Declared in:** [nixos/modules/programs/onlyoffice.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/onlyoffice.nix)

## `programs.onlyoffice.extraFontPackages`

Additional fonts to include with onlyoffice.

**Type:** `list of package`

**Default:**

```nix
config.fonts.packages
```

**Example:**

```nix
config.fonts.packages ++ [ pkgs.nanum pkgs.liberation_ttf ]
```

**Declared in:** [nixos/modules/programs/onlyoffice.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/onlyoffice.nix)
