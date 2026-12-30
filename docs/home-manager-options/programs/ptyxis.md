---
title: "programs.ptyxis"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/ptyxis.html"
license: "MIT"
options: 3
---

# programs.ptyxis

## `programs.ptyxis.enable`

Whether to enable ptyxis.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/ptyxis.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ptyxis.nix)

## `programs.ptyxis.package`

The ptyxis package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.ptyxis
```

**Declared in:** [home-manager/modules/programs/ptyxis.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ptyxis.nix)

## `programs.ptyxis.palettes`

Written to `$XDG_CONFIG_HOME/org.gnome.Prompt/palettes/NAME.palette`. See <https://gitlab.gnome.org/chergert/ptyxis/-/tree/main/data/palettes> for more information.

**Type:** `attribute set of ((attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))) or absolute path or string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  myPalette = {
    Palette.Name = "My awesome theme";
    Light = {
      Foreground="#E2E2E3";
      Background="#2C2E34";
      Color0="#2C2E34";
      Color1="#FC5D7C";
      Color2="#9ED072";
      Color3="#E7C664";
      Color4="#F39660";
    };
  };
}
```

**Declared in:** [home-manager/modules/programs/ptyxis.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ptyxis.nix)
