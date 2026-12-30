---
title: "programs.yazi"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/yazi.html"
license: "MIT"
options: 18
---

# programs.yazi

## `programs.yazi.enable`

Whether to enable yazi.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/yazi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/yazi.nix)

## `programs.yazi.enableBashIntegration`

Whether to enable Bash integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableBashIntegration`](../home.md#homeshellenablebashintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/yazi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/yazi.nix)

## `programs.yazi.enableFishIntegration`

Whether to enable Fish integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableFishIntegration`](../home.md#homeshellenablefishintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/yazi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/yazi.nix)

## `programs.yazi.enableNushellIntegration`

Whether to enable Nushell integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableNushellIntegration`](../home.md#homeshellenablenushellintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/yazi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/yazi.nix)

## `programs.yazi.enableZshIntegration`

Whether to enable Zsh integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableZshIntegration`](../home.md#homeshellenablezshintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/yazi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/yazi.nix)

## `programs.yazi.package`

The yazi package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.yazi
```

**Declared in:** [home-manager/modules/programs/yazi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/yazi.nix)

## `programs.yazi.extraPackages`

Extra packages to make available to yazi.

These packages will be added to the yazi wrapper's PATH.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
with pkgs; [
  glow
  ouch
]
```

**Declared in:** [home-manager/modules/programs/yazi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/yazi.nix)

## `programs.yazi.flavors`

Pre-made themes. Values should be a package or path containing the required files. Will be linked to `$XDG_CONFIG_HOME/yazi/flavors/<name>.yazi`.

See <https://yazi-rs.github.io/docs/flavors/overview/> for documentation.

**Type:** `attribute set of (absolute path or package)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  foo = ./foo;
  bar = pkgs.bar;
}
```

**Declared in:** [home-manager/modules/programs/yazi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/yazi.nix)

## `programs.yazi.initLua`

The init.lua for Yazi itself.

**Type:** `null or absolute path or strings concatenated with "\n"`

**Default:**

```nix
null
```

**Example:**

```nix
./init.lua
```

**Declared in:** [home-manager/modules/programs/yazi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/yazi.nix)

## `programs.yazi.keymap`

Configuration written to `$XDG_CONFIG_HOME/yazi/keymap.toml`.

See <https://yazi-rs.github.io/docs/configuration/keymap> for the full list of options.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  input.prepend_keymap = [
    { run = "close"; on = [ "<C-q>" ]; }
    { run = "close --submit"; on = [ "<Enter>" ]; }
    { run = "escape"; on = [ "<Esc>" ]; }
    { run = "backspace"; on = [ "<Backspace>" ]; }
  ];
  mgr.prepend_keymap = [
    { run = "escape"; on = [ "<Esc>" ]; }
    { run = "quit"; on = [ "q" ]; }
    { run = "close"; on = [ "<C-q>" ]; }
  ];
}
```

**Declared in:** [home-manager/modules/programs/yazi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/yazi.nix)

## `programs.yazi.plugins`

Lua plugins. Values can be a package or path (linked as-is), or an attribute set with `package`, `setup`, and `settings`.

Plugins with `setup` set to `true` generate a `require("{name}"):setup({...})` call in `$XDG_CONFIG_HOME/yazi/init.lua`, written before any `initLua` content.

See <https://yazi-rs.github.io/docs/plugins/overview> for documentation.

**Type:** `attribute set of ((submodule) or (absolute path or package) convertible to it)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  # package only, no setup call
  foo = pkgs.foo;

  # empty setup call: require("bar"):setup()
  bar = {
    package = pkgs.bar;
    setup = true;
  };

  # setup call with settings
  baz = {
    package = pkgs.baz;
    setup = true;
    settings = {
      part_separator = { open = ""; close = ""; };
      tab_width = 20;
    };
  };
}
```

**Declared in:** [home-manager/modules/programs/yazi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/yazi.nix)

## `programs.yazi.plugins.<name>.package`

Package or path for the plugin. Will be linked to `$XDG_CONFIG_HOME/yazi/plugins/<name>.yazi`.

**Type:** `absolute path or package`

**Declared in:** [home-manager/modules/programs/yazi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/yazi.nix)

## `programs.yazi.plugins.<name>.settings`

Attribute set passed to the plugin's `setup()` as a Lua table (via `lib.generators.toLua`). Values created with `lib.generators.mkLuaInline` are rendered as raw Lua expressions. Only used when `setup` is `true`. When empty, `setup()` is called with no arguments.

**Type:** `attribute set`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/yazi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/yazi.nix)

## `programs.yazi.plugins.<name>.setup`

When `true`, generates a `require("{name}"):setup({...})` call in `$XDG_CONFIG_HOME/yazi/init.lua`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/yazi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/yazi.nix)

## `programs.yazi.settings`

Configuration written to `$XDG_CONFIG_HOME/yazi/yazi.toml`.

See <https://yazi-rs.github.io/docs/configuration/yazi> for the full list of options.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  log = {
    enabled = false;
  };
  mgr = {
    show_hidden = false;
    sort_by = "mtime";
    sort_dir_first = true;
    sort_reverse = true;
  };
}
```

**Declared in:** [home-manager/modules/programs/yazi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/yazi.nix)

## `programs.yazi.shellWrapperName`

Name of the shell wrapper to be called.

**Type:** `string`

**Default:**

```nix
if lib.versionAtLeast config.home.stateVersion "26.05" then "y" else "yy"
```

**Example:**

```nix
"yy"
```

**Declared in:** [home-manager/modules/programs/yazi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/yazi.nix)

## `programs.yazi.theme`

Configuration written to `$XDG_CONFIG_HOME/yazi/theme.toml`.

See <https://yazi-rs.github.io/docs/configuration/theme> for the full list of options

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  filetype = {
    rules = [
      { fg = "#7AD9E5"; mime = "image/*"; }
      { fg = "#F3D398"; mime = "video/*"; }
      { fg = "#F3D398"; mime = "audio/*"; }
      { fg = "#CD9EFC"; mime = "application/bzip"; }
    ];
  };
}
```

**Declared in:** [home-manager/modules/programs/yazi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/yazi.nix)

## `programs.yazi.vfs`

Configuration written to `$XDG_CONFIG_HOME/yazi/vfs.toml`.

See <https://yazi-rs.github.io/docs/configuration/vfs> for the full list of options

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  services = {
    my-server = {
      host = "1.2.3.4";
      port = 22;
      type = "sftp";
      user = "root";
    };
  };
}
```

**Declared in:** [home-manager/modules/programs/yazi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/yazi.nix)
