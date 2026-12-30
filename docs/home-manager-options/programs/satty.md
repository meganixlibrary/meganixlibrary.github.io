---
title: "programs.satty"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/satty.html"
license: "MIT"
options: 3
---

# programs.satty

## `programs.satty.enable`

Whether to enable Satty - Modern Screenshot Annotation.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/satty.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/satty.nix)

## `programs.satty.package`

The satty package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.satty
```

**Declared in:** [home-manager/modules/programs/satty.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/satty.nix)

## `programs.satty.settings`

Configuration for Satty written to `$XDG_CONFIG_HOME/satty/config.toml`.

See the [Satty documentation](https://github.com/gabm/Satty#configuration-file) for available options.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  general = {
    fullscreen = true;
    corner-roundness = 12;
    initial-tool = "brush";
    output-filename = "/tmp/test-%Y-%m-%d_%H:%M:%S.png";
  };
  color-palette = {
    palette = [ "#00ffff" "#a52a2a" "#dc143c" "#ff1493" "#ffd700" "#008000" ];
  };
}
```

**Declared in:** [home-manager/modules/programs/satty.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/satty.nix)
