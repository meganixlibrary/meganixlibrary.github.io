---
title: "programs.tuicr"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/tuicr.html"
license: "MIT"
options: 4
---

# programs.tuicr

## `programs.tuicr.enable`

Whether to enable tuicr, a tui for code review with vim keybindings.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/tuicr.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/tuicr.nix)

## `programs.tuicr.package`

The tuicr package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.tuicr
```

**Declared in:** [home-manager/modules/programs/tuicr.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/tuicr.nix)

## `programs.tuicr.settings`

Configuration written to `$XDG_CONFIG_HOME/tuicr/config.toml`. For available settings see <https://github.com/agavra/tuicr/blob/main/docs/CONFIG.md>

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  appearance = "system";
  comment_types = [
    {
      color = "red";
      definition = "must fix before merge";
      id = "issue";
    }
  ];
  comment_vim = false;
  diff_view = "side-by-side";
  editor = "nvim";
  ignore_whitespace = false;
  leader = ";";
  mouse = true;
  relative_line_numbers = false;
  theme = "catppuccin-mocha";
}
```

**Declared in:** [home-manager/modules/programs/tuicr.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/tuicr.nix)

## `programs.tuicr.themes`

Local tuicr themes. Each attribute name is the theme name and each value is a path to a flat TOML theme file. Files are linked to `$XDG_CONFIG_HOME/tuicr/themes/<name>.toml`. Select one with `settings.theme = "<name>"`.

Bundled theme names take precedence over local files with the same name. For the list of palette keys and bundled themes, see <https://github.com/agavra/tuicr/blob/main/docs/CONFIG.md#themes>.

**Type:** `attribute set of absolute path`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  my-theme = ./my-theme.toml;
}
```

**Declared in:** [home-manager/modules/programs/tuicr.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/tuicr.nix)
