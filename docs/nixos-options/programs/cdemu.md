---
title: "programs.cdemu"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.cdemu"
license: "MIT"
options: 4
---

# programs.cdemu

## `programs.cdemu.enable`

`cdemu` for members of [`programs.cdemu.group`](#programscdemugroup).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/programs/cdemu.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/cdemu.nix)

## `programs.cdemu.group`

Group that users must be in to use `cdemu`.

**Type:** `string`

**Default:**

```nix
"cdrom"
```

**Declared in:** [nixos/modules/programs/cdemu.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/cdemu.nix)

## `programs.cdemu.gui`

Whether to install the `cdemu` GUI (gCDEmu).

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/programs/cdemu.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/cdemu.nix)

## `programs.cdemu.image-analyzer`

Whether to install the image analyzer.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/programs/cdemu.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/cdemu.nix)
