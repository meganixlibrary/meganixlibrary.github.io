---
title: "programs.tmux"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/tmux.html"
license: "MIT"
options: 29
---

# programs.tmux

## `programs.tmux.enable`

Whether to enable tmux.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/tmux.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/tmux.nix)

## `programs.tmux.package`

The tmux package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.tmux
```

**Declared in:** [home-manager/modules/programs/tmux.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/tmux.nix)

## `programs.tmux.aggressiveResize`

Resize the window to the size of the smallest session for which it is the current window.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/tmux.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/tmux.nix)

## `programs.tmux.baseIndex`

Base index for windows and panes.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
0
```

**Example:**

```nix
1
```

**Declared in:** [home-manager/modules/programs/tmux.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/tmux.nix)

## `programs.tmux.clock24`

Use 24 hour clock.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/tmux.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/tmux.nix)

## `programs.tmux.customPaneNavigationAndResize`

Override the hjkl and HJKL bindings for pane navigation and resizing in VI mode.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/tmux.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/tmux.nix)

## `programs.tmux.disableConfirmationPrompt`

Disable confirmation prompt before killing a pane or window

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/tmux.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/tmux.nix)

## `programs.tmux.escapeTime`

Time in milliseconds for which tmux waits after an escape is input.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
10
```

**Example:**

```nix
0
```

**Declared in:** [home-manager/modules/programs/tmux.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/tmux.nix)

## `programs.tmux.extraConfig`

Additional configuration to add to `tmux.conf`.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [home-manager/modules/programs/tmux.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/tmux.nix)

## `programs.tmux.focusEvents`

On supported terminals, request focus events and pass them through to applications running in tmux.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/tmux.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/tmux.nix)

## `programs.tmux.historyLimit`

Maximum number of lines held in window history.

**Type:** `positive integer, meaning >0`

**Default:**

```nix
2000
```

**Example:**

```nix
5000
```

**Declared in:** [home-manager/modules/programs/tmux.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/tmux.nix)

## `programs.tmux.keyMode`

VI or Emacs style shortcuts.

**Type:** `one of "emacs", "vi"`

**Default:**

```nix
"emacs"
```

**Example:**

```nix
"vi"
```

**Declared in:** [home-manager/modules/programs/tmux.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/tmux.nix)

## `programs.tmux.mouse`

Whether to enable mouse support.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/tmux.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/tmux.nix)

## `programs.tmux.newSession`

Automatically spawn a session if trying to attach and none are running.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/tmux.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/tmux.nix)

## `programs.tmux.plugins`

List of tmux plugins to be included at the end of your tmux configuration. The sensible plugin, however, is defaulted to run at the top of your configuration.

**Type:** `list of plugin packages or submodules`

**Default:**

```nix
[ ]
```

**Example:**

```nix
with pkgs; [
  tmuxPlugins.cpu
  {
    plugin = tmuxPlugins.resurrect;
    extraConfig = "set -g @resurrect-strategy-nvim 'session'";
  }
  {
    plugin = tmuxPlugins.continuum;
    extraConfig = ''
      set -g @continuum-restore 'on'
      set -g @continuum-save-interval '60' # minutes
    '';
  }
]
```

**Declared in:** [home-manager/modules/programs/tmux.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/tmux.nix)

## `programs.tmux.plugins.*.extraConfig`

Additional configuration for the associated plugin.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

## `programs.tmux.plugins.*.plugin`

The plugin package to use. Path of the configuration file to include.

**Type:** `package`

**Example:**

```nix
pkgs.tmuxPlugins.sensible
```

## `programs.tmux.prefix`

Set the prefix key. Overrules the "shortcut" option when set.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"C-a"
```

**Declared in:** [home-manager/modules/programs/tmux.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/tmux.nix)

## `programs.tmux.resizeAmount`

Number of lines/columns when resizing.

**Type:** `positive integer, meaning >0`

**Default:**

```nix
5
```

**Example:**

```nix
10
```

**Declared in:** [home-manager/modules/programs/tmux.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/tmux.nix)

## `programs.tmux.reverseSplit`

Reverse the window split shortcuts.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/tmux.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/tmux.nix)

## `programs.tmux.secureSocket`

Store tmux socket under `/run`, which is more secure than `/tmp`, but as a downside it doesn't survive user logout.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/tmux.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/tmux.nix)

## `programs.tmux.sensibleOnTop`

Run the sensible plugin at the top of the configuration. It is possible to override the sensible settings using the [`programs.tmux.extraConfig`](#programstmuxextraconfig) option.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/tmux.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/tmux.nix)

## `programs.tmux.shell`

Set the default-shell tmux variable.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
${pkgs.zsh}/bin/zsh
```

**Declared in:** [home-manager/modules/programs/tmux.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/tmux.nix)

## `programs.tmux.shortcut`

CTRL following by this key is used as the main shortcut.

**Type:** `string`

**Default:**

```nix
"b"
```

**Example:**

```nix
"a"
```

**Declared in:** [home-manager/modules/programs/tmux.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/tmux.nix)

## `programs.tmux.terminal`

Set the \$TERM variable.

**Type:** `string`

**Default:**

```nix
"screen"
```

**Example:**

```nix
"screen-256color"
```

**Declared in:** [home-manager/modules/programs/tmux.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/tmux.nix)

## `programs.tmux.tmuxinator.enable`

Whether to enable tmuxinator.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/tmuxinator.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/tmuxinator.nix)

## `programs.tmux.tmuxinator.package`

The tmuxinator package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.tmuxinator
```

**Declared in:** [home-manager/modules/programs/tmuxinator.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/tmuxinator.nix)

## `programs.tmux.tmuxinator.projects`

Tmuxinator projects to write to `$HOME/.config/tmuxinator`. One project configuration file is generated per attribute. See <https://github.com/tmuxinator/tmuxinator> for the project configuration format.

**Type:** `attribute set of (YAML 1.1 value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  myproject = {
    root = "~/code/myproject";
    windows = [
      {
        editor = {
          layout = "main-vertical";
          panes = [
            {
              editor = [
                "vim"
              ];
            }
            "guard"
          ];
        };
      }
      {
        server = "bundle exec rails s";
      }
      {
        logs = "tail -f log/development.log";
      }
    ];
  };
}
```

**Declared in:** [home-manager/modules/programs/tmuxinator.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/tmuxinator.nix)

## `programs.tmux.tmuxp.enable`

Whether to enable tmuxp.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/tmux.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/tmux.nix)
