---
title: "editorconfig"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/editorconfig.html"
license: "MIT"
options: 2
---

# editorconfig

## `editorconfig.enable`

Whether to enable EditorConfig home configuration file.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/misc/editorconfig.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/editorconfig.nix)

## `editorconfig.settings`

Configuration written to `$HOME/.editorconfig`. `root = true` is automatically added to the file, it must not be added here. See <https://editorconfig.org> for documentation.

**Type:** `attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "*" = {
    charset = "utf-8";
    end_of_line = "lf";
    trim_trailing_whitespace = true;
    insert_final_newline = true;
    max_line_width = 78;
    indent_style = "space";
    indent_size = 4;
  };
};
```

**Declared in:** [home-manager/modules/misc/editorconfig.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/editorconfig.nix)
