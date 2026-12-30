---
title: "programs.zellij"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/zellij.html"
license: "MIT"
options: 12
---

# programs.zellij

## `programs.zellij.enable`

Whether to enable Zellij.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/zellij.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/zellij.nix)

## `programs.zellij.enableBashIntegration`

Whether to enable Bash integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableBashIntegration`](../home.md#homeshellenablebashintegration)

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/zellij.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/zellij.nix)

## `programs.zellij.enableFishIntegration`

Whether to enable Fish integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableFishIntegration`](../home.md#homeshellenablefishintegration)

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/zellij.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/zellij.nix)

## `programs.zellij.enableZshIntegration`

Whether to enable Zsh integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableZshIntegration`](../home.md#homeshellenablezshintegration)

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/zellij.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/zellij.nix)

## `programs.zellij.package`

The zellij package to use.

**Type:** `package`

**Default:**

```nix
pkgs.zellij
```

**Declared in:** [home-manager/modules/programs/zellij.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/zellij.nix)

## `programs.zellij.attachExistingSession`

Whether to attach to the default session after being autostarted if a Zellij session already exists.

Variable is checked in `auto-start` script. Requires shell integration to be enabled to have effect.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/zellij.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/zellij.nix)

## `programs.zellij.exitShellOnExit`

Whether to exit the shell when Zellij exits after being autostarted.

Variable is checked in `auto-start` script. Requires shell integration to be enabled to have effect.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/zellij.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/zellij.nix)

## `programs.zellij.extraConfig`

Extra configuration lines to add to `$XDG_CONFIG_HOME/zellij/config.kdl`.

This does not support zellij.yaml and it's mostly a workaround for https://github.com/nix-community/home-manager/issues/4659.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  keybinds {
      // keybinds are divided into modes
      normal {
          // bind instructions can include one or more keys (both keys will be bound separately)
          // bind keys can include one or more actions (all actions will be performed with no sequential guarantees)
          bind "Ctrl g" { SwitchToMode "locked"; }
          bind "Ctrl p" { SwitchToMode "pane"; }
          bind "Alt n" { NewPane; }
          bind "Alt h" "Alt Left" { MoveFocusOrTab "Left"; }
      }
      pane {
          bind "h" "Left" { MoveFocus "Left"; }
          bind "l" "Right" { MoveFocus "Right"; }
          bind "j" "Down" { MoveFocus "Down"; }
          bind "k" "Up" { MoveFocus "Up"; }
          bind "p" { SwitchFocus; }
      }
      locked {
          bind "Ctrl g" { SwitchToMode "normal"; }
      }
  }
''
```

**Declared in:** [home-manager/modules/programs/zellij.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/zellij.nix)

## `programs.zellij.layouts`

Configuration written to `$XDG_CONFIG_HOME/zellij/layouts/<layout>.kdl`.

See <https://zellij.dev/documentation> for the full list of options.

**Type:** `attribute set of (YAML 1.1 value or absolute path or strings concatenated with "\n")`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  dev = {
    layout = {
      _children = [
        {
          default_tab_template = {
            _children = [
              {
                pane = {
                  borderless = true;
                  plugin = {
                    location = "zellij:tab-bar";
                  };
                  size = 1;
                };
              }
              {
                children = { };
              }
              {
                pane = {
                  borderless = true;
                  plugin = {
                    location = "zellij:status-bar";
                  };
                  size = 2;
                };
              }
            ];
          };
        }
        {
          tab = {
            _children = [
              {
                pane = {
                  command = "nvim";
                };
              }
            ];
            _props = {
              focus = true;
              name = "Project";
            };
          };
        }
        {
          tab = {
            _children = [
              {
                pane = {
                  command = "lazygit";
                };
              }
            ];
            _props = {
              name = "Git";
            };
          };
        }
        {
          tab = {
            _children = [
              {
                pane = {
                  command = "yazi";
                };
              }
            ];
            _props = {
              name = "Files";
            };
          };
        }
        {
          tab = {
            _children = [
              {
                pane = {
                  command = "zsh";
                };
              }
            ];
            _props = {
              name = "Shell";
            };
          };
        }
      ];
    };
  };
}
```

**Declared in:** [home-manager/modules/programs/zellij.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/zellij.nix)

## `programs.zellij.plugins`

List of Zellij plugins

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
with pkgs.zellijPlugins; [ jbz vim-zellij-navigator zjstatus ]
```

**Declared in:** [home-manager/modules/programs/zellij.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/zellij.nix)

## `programs.zellij.settings`

Configuration written to `$XDG_CONFIG_HOME/zellij/config.kdl`.

If `programs.zellij.package.version` is older than 0.32.0, then the configuration is written to `$XDG_CONFIG_HOME/zellij/config.yaml`.

See <https://zellij.dev/documentation> for the full list of options.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  theme = "custom";
  themes.custom.fg = "#ffffff";
  keybinds._props.clear-defaults = true;
  keybinds.pane._children = [
    {
      bind = {
        _args = ["e"];
        _children = [
          { TogglePaneEmbedOrFloating = {}; }
          { SwitchToMode._args = ["locked"]; }
        ];
      };
    }
    {
      bind = {
        _args = ["left"];
        MoveFocus = ["left"];
      };
    }
  ];
}
```

**Declared in:** [home-manager/modules/programs/zellij.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/zellij.nix)

## `programs.zellij.themes`

Each them is written to `$XDG_CONFIG_HOME/zellij/themes/NAME.kdl`. See <https://zellij.dev/documentation/themes.html> for more information.

**Type:** `attribute set of (YAML 1.1 value or absolute path or strings concatenated with "\n")`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/zellij.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/zellij.nix)
