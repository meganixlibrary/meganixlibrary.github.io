---
title: "programs.stylua"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/stylua.html"
license: "MIT"
options: 3
---

# programs.stylua

## `programs.stylua.enable`

Whether to enable stylua, a formatter for lua.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/stylua.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/stylua.nix)

## `programs.stylua.package`

The stylua package to use.

**Type:** `package`

**Default:**

```nix
pkgs.stylua
```

**Declared in:** [home-manager/modules/programs/stylua.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/stylua.nix)

## `programs.stylua.settings`

Configuration options that are written to `XDG_CONFIG_HOME/stylua/stylua.toml`

See <https://github.com/JohnnyMorganz/StyLua#options> for more options.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  call_parentheses = "Always";
  collapse_simple_statement = "Always";
  column_width = 85;
  indent_type = "Spaces";
  indent_width = 2;
  line_endings = "Unix";
  quote_style = "AutoPreferSingle";
}
```

**Declared in:** [home-manager/modules/programs/stylua.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/stylua.nix)
