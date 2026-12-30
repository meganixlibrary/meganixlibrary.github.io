---
title: "programs.retroarch"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/retroarch.html"
license: "MIT"
options: 7
---

# programs.retroarch

## `programs.retroarch.enable`

Whether to enable RetroArch.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/retroarch.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/retroarch.nix)

## `programs.retroarch.package`

The retroarch package to use.

**Type:** `package`

**Default:**

```nix
pkgs.retroarch-bare
```

**Declared in:** [home-manager/modules/programs/retroarch.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/retroarch.nix)

## `programs.retroarch.cores`

RetroArch cores to enable. You can provide custom core packages.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  mgba.enable = true;  # Uses pkgs.libretro.mgba
  snes9x = {
    enable = true;
    package = pkgs.libretro.snes9x2010;
  };
  custom-core = {
    enable = true;
    package = pkgs.callPackage ./custom-core.nix { };
  };
}
```

**Declared in:** [home-manager/modules/programs/retroarch.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/retroarch.nix)

## `programs.retroarch.cores.<name>.enable`

Whether to enable RetroArch core.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/retroarch.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/retroarch.nix)

## `programs.retroarch.cores.<name>.package`

The ‹name› package to use.

**Type:** `package`

**Default:**

```nix
pkgs.libretro."‹name›"
```

**Declared in:** [home-manager/modules/programs/retroarch.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/retroarch.nix)

## `programs.retroarch.finalPackage`

Resulting RetroArch package.

**Type:** `package` (read only)

**Declared in:** [home-manager/modules/programs/retroarch.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/retroarch.nix)

## `programs.retroarch.settings`

RetroArch configuration settings.

See <https://github.com/libretro/RetroArch/blob/master/retroarch.cfg> for available configuration options.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  input_max_users = "4";
  menu_scale_factor = "0.950000";
  netplay_nickname = "username";
  video_driver = "vulkan";
  video_fullscreen = "true";
}
```

**Declared in:** [home-manager/modules/programs/retroarch.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/retroarch.nix)
