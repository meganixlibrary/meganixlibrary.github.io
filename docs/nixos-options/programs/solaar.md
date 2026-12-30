---
title: "programs.solaar"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.solaar"
license: "MIT"
options: 6
---

# programs.solaar

## `programs.solaar.enable`

Whether to enable Solaar, the open source driver for Logitech devices..

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/solaar.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/solaar.nix)

## `programs.solaar.package`

The solaar package to use.

**Type:** `package`

**Default:**

```nix
pkgs.solaar
```

**Declared in:** [nixos/modules/programs/solaar.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/solaar.nix)

## `programs.solaar.userService.enable`

Whether to enable Enable the solaar systemd service for each user..

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/solaar.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/solaar.nix)

## `programs.solaar.userService.batteryIcons`

Prefer regular battery / symbolic battery / solaar icons.

**Type:** `one of "regular", "symbolic", "solaar"`

**Default:**

```nix
"regular"
```

**Declared in:** [nixos/modules/programs/solaar.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/solaar.nix)

## `programs.solaar.userService.extraArgs`

Extra arguments to pass to Solaar.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--restart-on-wake-up"
]
```

**Declared in:** [nixos/modules/programs/solaar.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/solaar.nix)

## `programs.solaar.userService.window`

Start with window showing / hidden / only (no tray icon).

**Type:** `one of "show", "hide", "only"`

**Default:**

```nix
"hide"
```

**Declared in:** [nixos/modules/programs/solaar.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/solaar.nix)
