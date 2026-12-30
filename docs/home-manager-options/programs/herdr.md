---
title: "programs.herdr"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/herdr.html"
license: "MIT"
options: 4
---

# programs.herdr

## `programs.herdr.enable`

Whether to enable Herdr.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/herdr.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/herdr.nix)

## `programs.herdr.package`

The herdr package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.herdr
```

**Declared in:** [home-manager/modules/programs/herdr.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/herdr.nix)

## `programs.herdr.mutableSettings`

Whether to merge declared settings into a writable Herdr configuration file during activation, preserving settings added by Herdr or the user. Declared values, including arrays, take precedence. Removing a declaration does not remove it from the file. Comments and formatting are not preserved. New files have mode 0600; existing files retain their permissions.

The default keeps the configuration file immutable. Switching back to immutable settings automatically replaces the writable file only when it is byte-identical to the declared settings. Changed files use Home Manager's normal collision and backup handling. Empty settings leave the file unmanaged.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/herdr.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/herdr.nix)

## `programs.herdr.settings`

Configuration written to `$XDG_CONFIG_HOME/herdr/config.toml`. See <https://herdr.dev/docs/configuration/> for the full list of options.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  keys = {
    command = [
      {
        command = "example.layout.apply";
        description = "apply layout";
        key = "prefix+l";
        type = "plugin_action";
      }
    ];
    prefix = "ctrl+b";
  };
  onboarding = false;
  terminal = {
    default_shell = "nu";
    new_cwd = "follow";
    shell_mode = "auto";
  };
  theme = {
    auto_switch = true;
    dark_name = "catppuccin";
    light_name = "catppuccin-latte";
    name = "catppuccin";
  };
  ui = {
    agent_panel_sort = "priority";
    sidebar_width = 32;
    sound = {
      enabled = true;
    };
    toast = {
      delivery = "herdr";
    };
  };
}
```

**Declared in:** [home-manager/modules/programs/herdr.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/herdr.nix)
