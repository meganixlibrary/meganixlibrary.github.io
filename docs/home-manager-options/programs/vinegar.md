---
title: "programs.vinegar"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/vinegar.html"
license: "MIT"
options: 3
---

# programs.vinegar

## `programs.vinegar.enable`

Whether to enable Vinegar.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/vinegar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vinegar.nix)

## `programs.vinegar.package`

The vinegar package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.vinegar
```

**Declared in:** [home-manager/modules/programs/vinegar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vinegar.nix)

## `programs.vinegar.settings`

Configuration written to `$XDG_CONFIG_HOME/vinegar/config.toml`.

See <https://github.com/vinegarhq/vinegar/tree/master/internal/config> for the available keys.

**Type:** `attribute set of (TOML value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  env = {
    WINEFSYNC = "1";
  };
  studio = {
    dxvk = false;
    env = {
      DXVK_HUD = "0";
      MANGOHUD = "1";
    };
    fflags = {
      DFIntTaskSchedulerTargetFps = 144;
    };
    renderer = "Vulkan";
  };
}
```

**Declared in:** [home-manager/modules/programs/vinegar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vinegar.nix)
