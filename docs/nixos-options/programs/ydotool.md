---
title: "programs.ydotool"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.ydotool"
license: "MIT"
options: 2
---

# programs.ydotool

## `programs.ydotool.enable`

Whether to enable ydotoold system service and `ydotool` for members of [`programs.ydotool.group`](#programsydotoolgroup). .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/ydotool.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/ydotool.nix)

## `programs.ydotool.group`

Group which users must be in to use `ydotool`.

**Type:** `string`

**Default:**

```nix
"ydotool"
```

**Declared in:** [nixos/modules/programs/ydotool.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/ydotool.nix)
