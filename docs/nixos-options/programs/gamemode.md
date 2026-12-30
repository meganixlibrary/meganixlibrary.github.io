---
title: "programs.gamemode"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.gamemode"
license: "MIT"
options: 4
---

# programs.gamemode

## `programs.gamemode.enable`

Whether to enable GameMode to optimise system performance on demand.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/gamemode.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/gamemode.nix)

## `programs.gamemode.enableRenice`

Whether to enable CAP_SYS_NICE on gamemoded to support lowering process niceness.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/gamemode.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/gamemode.nix)

## `programs.gamemode.package`

The gamemode package to use.

**Type:** `package`

**Default:**

```nix
pkgs.gamemode
```

**Declared in:** [nixos/modules/programs/gamemode.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/gamemode.nix)

## `programs.gamemode.settings`

System-wide configuration for GameMode (/etc/gamemode.ini). See `gamemoded(8)` man page for available settings.

**Type:** `attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string) or a list of them for duplicate keys)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  general = {
    renice = 10;
  };

  # Warning: GPU optimisations have the potential to damage hardware
  gpu = {
    apply_gpu_optimisations = "accept-responsibility";
    gpu_device = 0;
    amd_performance_level = "high";
  };

  custom = {
    start = "${pkgs.libnotify}/bin/notify-send 'GameMode started'";
    end = "${pkgs.libnotify}/bin/notify-send 'GameMode ended'";
  };
}
```

**Declared in:** [nixos/modules/programs/gamemode.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/gamemode.nix)
