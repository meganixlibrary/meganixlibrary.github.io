---
title: "programs.foliate"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/foliate.html"
license: "MIT"
options: 4
---

# programs.foliate

## `programs.foliate.enable`

Whether to enable Foliate.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/foliate.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/foliate.nix)

## `programs.foliate.package`

The foliate package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.foliate
```

**Declared in:** [home-manager/modules/programs/foliate.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/foliate.nix)

## `programs.foliate.settings`

Added to `config.dconf.settings` under `com/github/johnfactotum/Foliate`, the scheme is defined at <https://github.com/johnfactotum/foliate/blob/gtk4/data/com.github.johnfactotum.Foliate.gschema.xml>

**Type:** `attribute set of ((GVariant value) or attribute set of (GVariant value))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  myTheme = {
    color-scheme = 0;
    library = {
      show-covers = true;
      view-mode = "grid";
    };
    "viewer/font" = {
      default-size = 12;
      monospace = "Maple Mono";
    };
    "viewer/view" = {
      theme = "myTheme.json";
    };
  };
}
```

**Declared in:** [home-manager/modules/programs/foliate.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/foliate.nix)

## `programs.foliate.themes`

Each theme is written to `$XDG_CONFIG_HOME/com.github.johnfactotum.Foliate/themes/NAME.json`. See <https://github.com/johnfactotum/foliate/blob/gtk4/src/themes.js> for implementation of themes in Foliate.

**Type:** `attribute set of (JSON value or string or absolute path)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  label = "My Theme";
  light = {
    fg = "#89b4fa";
    bg = "#1e1e2e";
    link = "#89b4fa";
  };
  dark = { };
}
```

**Declared in:** [home-manager/modules/programs/foliate.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/foliate.nix)
