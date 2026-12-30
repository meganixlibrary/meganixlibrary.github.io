---
title: "services.dunst"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.dunst"
license: "MIT"
options: 5
---

# services.dunst

## `services.dunst.enable`

Whether to enable Dunst notification daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/desktops/dunst.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/dunst.nix)

## `services.dunst.enableWayland`

Whether to enable Wayland support.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/desktops/dunst.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/dunst.nix)

## `services.dunst.enableX11`

Whether to enable X11 support.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/desktops/dunst.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/dunst.nix)

## `services.dunst.package`

The dunst package to use.

**Type:** `package`

**Default:**

```nix
pkgs.dunst
```

**Declared in:** [nixos/modules/services/desktops/dunst.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/dunst.nix)

## `services.dunst.settings`

Dunst configuration, see dunst(5)

**Type:** `attribute set of attribute set of (INI atom (null, bool, int, float or string) or attribute set of (INI atom (null, bool, int, float or string)))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  global = {
    width = 300;
    height = 300;
    offset = "30x50";
    origin = "top-right";
    transparency = 10;
    frame_color = "#eceff1";
    font = "Droid Sans 9";
  };

  urgency_normal = {
    background = "#37474f";
    foreground = "#eceff1";
    timeout = 10;
  };
};
```

**Declared in:** [nixos/modules/services/desktops/dunst.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/dunst.nix)
