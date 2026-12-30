---
title: "services.bootvine"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.bootvine"
license: "MIT"
options: 3
---

# services.bootvine

## `services.bootvine.enable`

Whether to enable bootvine, a live dependency tree of systemd jobs on the boot console, similar to nix-output-monitor for nix builds. It starts in the initrd and survives the switch to the real root. It hands the console back once the display manager switches to its terminal or the default target is reached, and comes back for shutdown until systemd hands over to systemd-shutdown .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/system/bootvine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/bootvine.nix)

## `services.bootvine.package`

The bootvine package to use.

**Type:** `package`

**Default:**

```nix
pkgs.bootvine
```

**Declared in:** [nixos/modules/services/system/bootvine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/bootvine.nix)

## `services.bootvine.settings`

Configuration for bootvine. `bootvine defaults --format nix` prints every key with its default. The build fails if `bootvine check` rejects the result (disabled if cfg.package is non-default and cross-compiling).

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  colors = {
    tree = {
      running-marker = "light-yellow";
    };
  };
  timing = {
    keep-final-frame-for = "500ms";
  };
}
```

**Declared in:** [nixos/modules/services/system/bootvine.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/bootvine.nix)
