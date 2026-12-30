---
title: "programs.vivid"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.vivid"
license: "MIT"
options: 3
---

# programs.vivid

## `programs.vivid.enable`

Whether to configure LS_COLORS with vivid.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/programs/vivid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/vivid.nix)

## `programs.vivid.package`

The vivid package to use.

**Type:** `package`

**Default:**

```nix
pkgs.vivid
```

**Example:**

```nix
vivid
```

**Declared in:** [nixos/modules/programs/vivid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/vivid.nix)

## `programs.vivid.theme`

Theme to be used (see `vivid themes`)

**Type:** `string`

**Default:**

```nix
"gruvbox-dark-soft"
```

**Example:**

```nix
"solarized-dark"
```

**Declared in:** [nixos/modules/programs/vivid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/vivid.nix)
