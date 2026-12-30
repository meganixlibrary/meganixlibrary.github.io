---
title: "programs.rofi"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/rofi.html"
license: "MIT"
options: 7
---

# programs.rofi

## `programs.rofi.enable`

Whether to enable Rofi: A window switcher, application launcher and dmenu replacement.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/rofi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/rofi.nix)

## `programs.rofi.package`

The rofi package to use.

**Type:** `package`

**Default:**

```nix
pkgs.rofi
```

**Example:**

```nix
pkgs.rofi.override { plugins = [ pkgs.rofi-emoji ]; }
```

**Declared in:** [home-manager/modules/programs/rofi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/rofi.nix)

## `programs.rofi.configPath`

Path where to put generated configuration file.

**Type:** `non-empty string`

**Default:**

```nix
"$XDG_CONFIG_HOME/rofi/config.rasi"
```

**Declared in:** [home-manager/modules/programs/rofi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/rofi.nix)

## `programs.rofi.finalPackage`

Resulting customized rofi package.

**Type:** `package` (read only)

**Declared in:** [home-manager/modules/programs/rofi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/rofi.nix)

## `programs.rofi.plugins`

List of rofi plugins to be installed.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ pkgs.rofi-calc ]
```

**Declared in:** [home-manager/modules/programs/rofi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/rofi.nix)

## `programs.rofi.settings`

Settings for the Rasi `configuration` block. See `rofi(1)`. Unset options use Rofi's defaults. No configuration file is generated unless non-null settings or a theme are configured. Use native names and values, including numeric locations and `"name:path"` strings for script modes. Use `config.lib.formats.rasi.mkLiteral` for unquoted Rasi values.

Ordinary and per-setting `lib.mkDefault` assignments override values supplied through the former modeled options. The deprecated `programs.rofi.extraConfig` alias retains its precedence over those options.

**Type:** `lazy attribute set of (null or (attribute set of (string or signed integer or boolean or (Rasi literal string) or list of (string or signed integer or boolean or (Rasi literal string)))) or string or signed integer or boolean or (Rasi literal string) or list of (string or signed integer or boolean or (Rasi literal string)))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  kb-primary-paste = "Control+V,Shift+Insert";
  kb-secondary-paste = "Control+v,Insert";
  "run,drun" = {
    display-name = "open:";
  };
}
```

**Declared in:** [home-manager/modules/programs/rofi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/rofi.nix)

## `programs.rofi.theme`

Name of theme or path to theme file in rasi format or attribute set with theme configuration. Available named themes can be viewed using the `rofi-theme-selector` tool.

**Type:** `null or string or absolute path or attribute set of ((attribute set of (string or signed integer or boolean or (Rasi literal string) or list of (string or signed integer or boolean or (Rasi literal string)))) or string)`

**Default:**

```nix
null
```

**Example:**

```nix
let
  # Use `mkLiteral` for string-like values that should show without
  # quotes, e.g.:
  # {
  #   foo = "abc"; => foo: "abc";
  #   bar = mkLiteral "abc"; => bar: abc;
  # };
  inherit (config.lib.formats.rasi) mkLiteral;
in {
  "*" = {
    background-color = mkLiteral "#000000";
    foreground-color = mkLiteral "rgba ( 250, 251, 252, 100 % )";
    border-color = mkLiteral "#FFFFFF";
    width = 512;
  };

  "#inputbar" = {
    children = map mkLiteral [ "prompt" "entry" ];
  };

  "#textbox-prompt-colon" = {
    expand = false;
    str = ":";
    margin = mkLiteral "0px 0.3em 0em 0em";
    text-color = mkLiteral "@foreground-color";
  };
}
```

**Declared in:** [home-manager/modules/programs/rofi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/rofi.nix)
