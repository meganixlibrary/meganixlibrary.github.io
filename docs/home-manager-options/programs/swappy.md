---
title: "programs.swappy"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/swappy.html"
license: "MIT"
options: 3
---

# programs.swappy

## `programs.swappy.enable`

Whether to enable swappy.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/swappy.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/swappy.nix)

## `programs.swappy.package`

The swappy package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.swappy
```

**Declared in:** [home-manager/modules/programs/swappy.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/swappy.nix)

## `programs.swappy.settings`

Configuration settings for swappy. All the available options can be found here: <https://github.com/jtheoof/swappy?tab=readme-ov-file#config>

**Type:** `attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  Default = {
    auto_save = false;
    custom_color = "rgba(193,125,17,1)";
    early_exit = false;
    fill_shape = false;
    line_size = 5;
    paint_mode = "brush";
    save_dir = "$HOME/Desktop";
    save_filename_format = "swappy-%Y%m%d-%H%M%S.png";
    show_panel = false;
    text_font = "sans-serif";
    text_size = 20;
    transparency = 50;
    transparent = false;
  };
}
```

**Declared in:** [home-manager/modules/programs/swappy.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/swappy.nix)
