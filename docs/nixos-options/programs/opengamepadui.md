---
title: "programs.opengamepadui"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.opengamepadui"
license: "MIT"
options: 11
---

# programs.opengamepadui

## `programs.opengamepadui.enable`

Whether to enable opengamepadui.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/opengamepadui.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/opengamepadui.nix)

## `programs.opengamepadui.package`

The OpenGamepadUI package to use.

**Type:** `package`

**Default:**

```nix
pkgs.opengamepadui
```

**Declared in:** [nixos/modules/programs/opengamepadui.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/opengamepadui.nix)

## `programs.opengamepadui.args`

Arguments to be passed to OpenGamepadUI

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/programs/opengamepadui.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/opengamepadui.nix)

## `programs.opengamepadui.extraPackages`

Additional packages to add to the OpenGamepadUI environment.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
with pkgs; [
  gamescope
]
```

**Declared in:** [nixos/modules/programs/opengamepadui.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/opengamepadui.nix)

## `programs.opengamepadui.fontPackages`

Font packages to use in OpenGamepadUI.

Defaults to system fonts, but could be overridden to use other fonts — useful for users who would like to customize CJK fonts used in opengamepadui. According to the [upstream issue](https://github.com/ValveSoftware/opengamepadui-for-linux/issues/10422#issuecomment-1944396010), opengamepadui only follows the per-user fontconfig configuration.

**Type:** `list of package`

**Default:**

```nix
builtins.filter lib.types.package.check config.fonts.packages
```

**Example:**

```nix
with pkgs; [ source-han-sans ]
```

**Declared in:** [nixos/modules/programs/opengamepadui.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/opengamepadui.nix)

## `programs.opengamepadui.gamescopeSession`

Run a GameScope driven OpenGamepadUI session from your display-manager

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/programs/opengamepadui.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/opengamepadui.nix)

## `programs.opengamepadui.gamescopeSession.enable`

Whether to enable GameScope Session.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/opengamepadui.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/opengamepadui.nix)

## `programs.opengamepadui.gamescopeSession.args`

Arguments to be passed to GameScope for the session.

**Type:** `list of string`

**Default:**

```nix
[
  "--prefer-output"
  "*,eDP-1"
  "--xwayland-count"
  "2"
  "--default-touch-mode"
  "4"
  "--hide-cursor-delay"
  "3000"
  "--fade-out-duration"
  "200"
  "--steam"
]
```

**Declared in:** [nixos/modules/programs/opengamepadui.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/opengamepadui.nix)

## `programs.opengamepadui.gamescopeSession.env`

Environmental variables to be passed to GameScope for the session.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/programs/opengamepadui.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/opengamepadui.nix)

## `programs.opengamepadui.inputplumber.enable`

Whether to enable Run InputPlumber service for input management and gamepad configuration. .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/opengamepadui.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/opengamepadui.nix)

## `programs.opengamepadui.powerstation.enable`

Whether to enable Run PowerStation service for TDP control and performance settings. .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/opengamepadui.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/opengamepadui.nix)
