---
title: "services.vellum"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.vellum"
license: "MIT"
options: 3
---

# services.vellum

## `services.vellum.enable`

Whether to enable vellum, a live screen annotation overlay for Wayland.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/wayland/vellum.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/wayland/vellum.nix)

## `services.vellum.package`

The vellum package to use.

**Type:** `package`

**Default:**

```nix
pkgs.vellum
```

**Declared in:** [nixos/modules/services/wayland/vellum.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/wayland/vellum.nix)

## `services.vellum.settings`

Configuration options for vellum. See available options at <https://github.com/greyxp1/vellum/blob/master/default-config.toml>.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  default_fill_shapes = true;
  default_tool = "arrow";
  feedback_duration_ms = 250;
  palette = [
    "#FF6B6B"
    "#FFD93D"
    "#6BCB77"
    "#4D96FF"
    "#845EC2"
  ];
  remember_last_tool = false;
  tools = {
    pen = {
      opacity = 0.75;
    };
  };
}
```

**Declared in:** [nixos/modules/services/wayland/vellum.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/wayland/vellum.nix)
