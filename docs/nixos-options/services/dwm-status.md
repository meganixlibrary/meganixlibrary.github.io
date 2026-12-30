---
title: "services.dwm-status"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.dwm-status"
license: "MIT"
options: 4
---

# services.dwm-status

## `services.dwm-status.enable`

Whether to enable dwm-status user service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/dwm-status.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/dwm-status.nix)

## `services.dwm-status.package`

The dwm-status package to use.

**Type:** `package`

**Default:**

```nix
pkgs.dwm-status
```

**Example:**

```nix
dwm-status.override { enableAlsaUtils = false; }
```

**Declared in:** [nixos/modules/services/misc/dwm-status.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/dwm-status.nix)

## `services.dwm-status.settings`

Config options for dwm-status, see <https://github.com/Gerschtli/dwm-status#configuration> for available options.

**Type:** `open submodule of (TOML value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  order = [
    "battery"
    "cpu_load"
    "time"
  ];
  time = {
    format = "%F %a %r";
    update_seconds = true;
  };
}
```

**Declared in:** [nixos/modules/services/misc/dwm-status.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/dwm-status.nix)

## `services.dwm-status.settings.order`

List of enabled features in order.

**Type:** `list of (one of "audio", "backlight", "battery", "cpu_load", "network", "time")`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/misc/dwm-status.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/dwm-status.nix)
