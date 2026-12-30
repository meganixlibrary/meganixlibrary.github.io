---
title: "programs.jjui"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/jjui.html"
license: "MIT"
options: 6
---

# programs.jjui

## `programs.jjui.enable`

Whether to enable jjui - A terminal user interface for jujutsu.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/jjui.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/jjui.nix)

## `programs.jjui.package`

The jjui package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.jjui
```

**Declared in:** [home-manager/modules/programs/jjui.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/jjui.nix)

## `programs.jjui.configDir`

The directory to contain jjui configuration files.

Home Manager does not set `JJUI_CONFIG_DIR` when this is `$XDG_CONFIG_HOME/jjui` on Linux with [`xdg.enable`](../xdg.md#xdgenable), or `$HOME/.config/jjui` otherwise, so jjui can load repository-specific configuration.

For other directories, Home Manager sets `JJUI_CONFIG_DIR` so jjui can find the configuration. This disables loading repository-specific `.jjui/config.toml` and `.jjui/config.lua` files.

On Darwin, Home Manager also sets `JJUI_CONFIG_DIR` when `configLua` or `plugins` is configured without `settings`, even at the default path. This prevents another directory's `config.toml` from redirecting jjui away from the managed Lua files. Custom [`xdg.configHome`](../xdg.md#xdgconfighome) paths also require the variable because jjui's automatic directory selection depends on existing `config.toml` files.

**Type:** `string`

**Default:**

```nix
${config.xdg.configHome}/jjui
```

**Example:**

```nix
${config.home.homeDirectory}/.jjui
```

**Declared in:** [home-manager/modules/programs/jjui.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/jjui.nix)

## `programs.jjui.configLua`

The content of the `(config.programs.jjui.configDir)/config.lua` file, set either by specifying a path to a Lua file or by providing a multi-line Lua string.

See <https://idursun.github.io/jjui/customization/config-lua/> for documentation on Lua support.

Use the option `plugins` to configure Lua plugins imported here.

**Type:** `null or absolute path or strings concatenated with "\n"`

**Default:**

```nix
null
```

**Example:**

```nix
''
  local foo = require("plugins.foo")
  local bar = require("plugins.bar")
  
  function setup(config)
    foo.setup(config)
    bar.setup("#5B8DEF", config)
  
    config.action("show diff in diffnav", function()
      local change_id = context.change_id()
      if not change_id or change_id == "" then
        flash({ text = "No revision selected", error = true })
        return
      end
  
      exec_shell(string.format("jj diff -r %q --git --color always | diffnav", change_id))
    end, { desc = "show diff in diffnav", key = "ctrl+d", scope = "revisions" })
  end
''
```

**Declared in:** [home-manager/modules/programs/jjui.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/jjui.nix)

## `programs.jjui.plugins`

Lua plugins, one per attribute. The \<name> attribute will become the plugin name, and the \<value> attribute is a path to a Lua file or a multi-line Lua string. Each attribute will be linked to `(config.programs.jjui.configDir)/plugins/<name>.lua` with \<value> content.

See <https://idursun.github.io/jjui/customization/config-lua/> for documentation on Lua support.

Remember to import the defined plugins in the `configLua` option.

**Type:** `attribute set of (absolute path or strings concatenated with "\n")`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  foo = ./foo.lua;
  bar = /* lua */ '\'
    local M = {}

    function M.setup(primary, config)
      config.ui = config.ui or {}
      config.ui.colors = config.ui.colors or {}

      config.ui.colors.title = { fg = primary, bold = true }
    end

    return M
  '\';
}
```

**Declared in:** [home-manager/modules/programs/jjui.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/jjui.nix)

## `programs.jjui.settings`

Options to add to the `(config.programs.jjui.configDir)/config.toml` file. See <https://idursun.github.io/jjui/customization/config-toml/> for options.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  revisions = {
    revset = "";
    template = "builtin_log_compact";
  };
}
```

**Declared in:** [home-manager/modules/programs/jjui.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/jjui.nix)
