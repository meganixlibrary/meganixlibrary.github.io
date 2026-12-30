---
title: "programs.cava"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/cava.html"
license: "MIT"
options: 3
---

# programs.cava

## `programs.cava.enable`

Whether to enable Cava audio visualizer.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/cava.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/cava.nix)

## `programs.cava.package`

The cava package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.cava
```

**Declared in:** [home-manager/modules/programs/cava.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/cava.nix)

## `programs.cava.settings`

Settings to be written to the Cava configuration file. See <https://github.com/karlstav/cava/blob/master/example_files/config> for all available options.

**Type:** `attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  general.framerate = 60;
  input.method = "alsa";
  smoothing.noise_reduction = 88;
  color = {
    background = "'#000000'";
    foreground = "'#FFFFFF'";
  };
}
```

**Declared in:** [home-manager/modules/programs/cava.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/cava.nix)
