---
title: "programs.xscreensaver"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.xscreensaver"
license: "MIT"
options: 3
---

# programs.xscreensaver

## `programs.xscreensaver.enable`

Whether to enable all of the xscreensaver programs.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/xscreensaver/xscreensaver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/xscreensaver/xscreensaver.nix)

## `programs.xscreensaver.package`

The xscreensaver package to use.

**Type:** `package`

**Default:**

```nix
pkgs.xscreensaver
```

**Declared in:** [nixos/modules/programs/xscreensaver/xscreensaver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/xscreensaver/xscreensaver.nix)

## `programs.xscreensaver.sonar.enable`

Whether to enable xscreensaver.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/xscreensaver/sonar.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/xscreensaver/sonar.nix)
