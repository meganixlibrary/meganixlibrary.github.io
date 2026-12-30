---
title: "programs.cavalier"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/cavalier.html"
license: "MIT"
options: 4
---

# programs.cavalier

## `programs.cavalier.enable`

Whether to enable Cava audio visualizer GUI.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/cavalier.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/cavalier.nix)

## `programs.cavalier.package`

The cavalier package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.cavalier
```

**Declared in:** [home-manager/modules/programs/cavalier.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/cavalier.nix)

## `programs.cavalier.settings.cava`

Settings to be written to the underlying Cava configuration file. See <https://github.com/karlstav/cava/blob/master/example_files/config> for all available options.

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

**Declared in:** [home-manager/modules/programs/cavalier.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/cavalier.nix)

## `programs.cavalier.settings.general`

Settings to be written to the Cavalier configuration file. See <https://github.com/NickvisionApps/Cavalier/blob/main/NickvisionCavalier.Shared/Models/Configuration.cs> for all available options.

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  ShowControls = true;
  ColorProfiles = [
    {
      Name = "Default";
      FgColors = [
        "#ffed333b"
        "#ffffa348"
        "#fff8e45c"
        "#ff57e389"
        "#ff62a0ea"
        "#ffc061cb"
      ];
      BgColors = [
        "#ff1e1e2e"
      ];
      Theme = 1;
    }
  ];
  ActiveProfile = 0;
}
```

**Declared in:** [home-manager/modules/programs/cavalier.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/cavalier.nix)
