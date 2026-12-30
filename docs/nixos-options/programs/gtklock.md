---
title: "programs.gtklock"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.gtklock"
license: "MIT"
options: 5
---

# programs.gtklock

## `programs.gtklock.enable`

Whether to enable gtklock, a GTK-based lockscreen for Wayland.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/wayland/gtklock.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wayland/gtklock.nix)

## `programs.gtklock.package`

The gtklock package to use.

**Type:** `package`

**Default:**

```nix
pkgs.gtklock
```

**Declared in:** [nixos/modules/programs/wayland/gtklock.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wayland/gtklock.nix)

## `programs.gtklock.config`

Configuration for gtklock. See [`gtklock(1)`](https://github.com/jovanlanik/gtklock/blob/master/man/gtklock.1.scd) man page for details.

**Type:** `attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string) or a non-empty list of them)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  main = {
    idle-hide = true;
    idle-timeout = 10;
  };
}
```

**Declared in:** [nixos/modules/programs/wayland/gtklock.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wayland/gtklock.nix)

## `programs.gtklock.modules`

gtklock modules to load.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
with pkgs; [
  gtklock-playerctl-module
  gtklock-powerbar-module
  gtklock-userinfo-module
]
```

**Declared in:** [nixos/modules/programs/wayland/gtklock.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wayland/gtklock.nix)

## `programs.gtklock.style`

CSS Stylesheet for gtklock. See [gtklock's wiki](https://github.com/jovanlanik/gtklock/wiki#Styling) for details.

**Type:** `null or strings concatenated with "\n"`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/programs/wayland/gtklock.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wayland/gtklock.nix)
