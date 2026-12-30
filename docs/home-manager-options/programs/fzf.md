---
title: "programs.fzf"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/fzf.html"
license: "MIT"
options: 41
---

# programs.fzf

## `programs.fzf.enable`

Whether to enable fzf - a command-line fuzzy finder.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/fzf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/fzf.nix)

## `programs.fzf.enableBashIntegration`

Whether to enable Bash integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableBashIntegration`](../home.md#homeshellenablebashintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/fzf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/fzf.nix)

## `programs.fzf.enableFishIntegration`

Whether to enable Fish integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableFishIntegration`](../home.md#homeshellenablefishintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/fzf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/fzf.nix)

## `programs.fzf.enableNushellIntegration`

Whether to enable Nushell integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableNushellIntegration`](../home.md#homeshellenablenushellintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/fzf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/fzf.nix)

## `programs.fzf.enableZshIntegration`

Whether to enable Zsh integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableZshIntegration`](../home.md#homeshellenablezshintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/fzf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/fzf.nix)

## `programs.fzf.package`

The fzf package to use. Shell integration requires the package's scripts under `share/fzf`.

**Type:** `package`

**Default:**

```nix
pkgs.fzf
```

**Declared in:** [home-manager/modules/programs/fzf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/fzf.nix)

## `programs.fzf.changeDirWidget.bash.command`

Shell-specific override for this widget command.

If this is `null`, the global command is used.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"fd --type d"
```

**Declared in:** [home-manager/modules/programs/fzf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/fzf.nix)

## `programs.fzf.changeDirWidget.bash.options`

Shell-specific override for this widget's command line options.

If this is `null`, the global options are used.

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Example:**

```nix
[
  "--preview 'tree -C {} | head -200'"
]
```

**Declared in:** [home-manager/modules/programs/fzf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/fzf.nix)

## `programs.fzf.changeDirWidget.command`

The command that gets executed as the source for fzf for the ALT-C keybinding.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"fd --type d"
```

**Declared in:** [home-manager/modules/programs/fzf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/fzf.nix)

## `programs.fzf.changeDirWidget.fish.command`

Shell-specific override for this widget command.

If this is `null`, the global command is used.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"fd --type d"
```

**Declared in:** [home-manager/modules/programs/fzf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/fzf.nix)

## `programs.fzf.changeDirWidget.fish.options`

Shell-specific override for this widget's command line options.

If this is `null`, the global options are used.

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Example:**

```nix
[
  "--preview 'tree -C {} | head -200'"
]
```

**Declared in:** [home-manager/modules/programs/fzf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/fzf.nix)

## `programs.fzf.changeDirWidget.nushell.command`

Shell-specific override for this widget command.

If this is `null`, the global command is used.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"fd --type d"
```

**Declared in:** [home-manager/modules/programs/fzf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/fzf.nix)

## `programs.fzf.changeDirWidget.nushell.options`

Shell-specific override for this widget's command line options.

If this is `null`, the global options are used.

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Example:**

```nix
[
  "--preview 'tree -C {} | head -200'"
]
```

**Declared in:** [home-manager/modules/programs/fzf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/fzf.nix)

## `programs.fzf.changeDirWidget.options`

Command line options for the ALT-C keybinding.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--preview 'tree -C {} | head -200'"
]
```

**Declared in:** [home-manager/modules/programs/fzf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/fzf.nix)

## `programs.fzf.changeDirWidget.zsh.command`

Shell-specific override for this widget command.

If this is `null`, the global command is used.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"fd --type d"
```

**Declared in:** [home-manager/modules/programs/fzf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/fzf.nix)

## `programs.fzf.changeDirWidget.zsh.options`

Shell-specific override for this widget's command line options.

If this is `null`, the global options are used.

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Example:**

```nix
[
  "--preview 'tree -C {} | head -200'"
]
```

**Declared in:** [home-manager/modules/programs/fzf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/fzf.nix)

## `programs.fzf.colors`

Color scheme options added to `FZF_DEFAULT_OPTS`. See <https://github.com/junegunn/fzf/wiki/Color-schemes> for documentation.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  bg = "#1e1e1e";
  "bg+" = "#1e1e1e";
  fg = "#d4d4d4";
  "fg+" = "#d4d4d4";
}
```

**Declared in:** [home-manager/modules/programs/fzf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/fzf.nix)

## `programs.fzf.defaultCommand`

The command that gets executed as the default source for fzf when running.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"fd --type f"
```

**Declared in:** [home-manager/modules/programs/fzf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/fzf.nix)

## `programs.fzf.defaultOptions`

Extra command line options given to fzf by default.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--height 40%"
  "--border"
]
```

**Declared in:** [home-manager/modules/programs/fzf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/fzf.nix)

## `programs.fzf.fileWidget.bash.command`

Shell-specific override for this widget command.

If this is `null`, the global command is used.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"fd --type f"
```

**Declared in:** [home-manager/modules/programs/fzf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/fzf.nix)

## `programs.fzf.fileWidget.bash.options`

Shell-specific override for this widget's command line options.

If this is `null`, the global options are used.

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Example:**

```nix
[
  "--preview 'head {}'"
]
```

**Declared in:** [home-manager/modules/programs/fzf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/fzf.nix)

## `programs.fzf.fileWidget.command`

The command that gets executed as the source for fzf for the CTRL-T keybinding.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"fd --type f"
```

**Declared in:** [home-manager/modules/programs/fzf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/fzf.nix)

## `programs.fzf.fileWidget.fish.command`

Shell-specific override for this widget command.

If this is `null`, the global command is used.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"fd --type f"
```

**Declared in:** [home-manager/modules/programs/fzf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/fzf.nix)

## `programs.fzf.fileWidget.fish.options`

Shell-specific override for this widget's command line options.

If this is `null`, the global options are used.

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Example:**

```nix
[
  "--preview 'head {}'"
]
```

**Declared in:** [home-manager/modules/programs/fzf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/fzf.nix)

## `programs.fzf.fileWidget.nushell.command`

Shell-specific override for this widget command.

If this is `null`, the global command is used.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"fd --type f"
```

**Declared in:** [home-manager/modules/programs/fzf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/fzf.nix)

## `programs.fzf.fileWidget.nushell.options`

Shell-specific override for this widget's command line options.

If this is `null`, the global options are used.

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Example:**

```nix
[
  "--preview 'head {}'"
]
```

**Declared in:** [home-manager/modules/programs/fzf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/fzf.nix)

## `programs.fzf.fileWidget.options`

Command line options for the CTRL-T keybinding.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--preview 'head {}'"
]
```

**Declared in:** [home-manager/modules/programs/fzf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/fzf.nix)

## `programs.fzf.fileWidget.zsh.command`

Shell-specific override for this widget command.

If this is `null`, the global command is used.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"fd --type f"
```

**Declared in:** [home-manager/modules/programs/fzf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/fzf.nix)

## `programs.fzf.fileWidget.zsh.options`

Shell-specific override for this widget's command line options.

If this is `null`, the global options are used.

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Example:**

```nix
[
  "--preview 'head {}'"
]
```

**Declared in:** [home-manager/modules/programs/fzf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/fzf.nix)

## `programs.fzf.historyWidget.bash.command`

Shell-specific override for this widget command.

If this is `null`, the global command is used.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
""
```

**Declared in:** [home-manager/modules/programs/fzf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/fzf.nix)

## `programs.fzf.historyWidget.bash.options`

Shell-specific override for this widget's command line options.

If this is `null`, the global options are used.

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Example:**

```nix
[
  "--sort"
  "--exact"
]
```

**Declared in:** [home-manager/modules/programs/fzf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/fzf.nix)

## `programs.fzf.historyWidget.command`

The command that gets executed as the source for fzf for the CTRL-R keybinding.

An empty string disables the CTRL-R binding, which is the supported way to yield CTRL-R to a history manager such as Atuin or McFly. Non-empty custom commands require fzf 0.66.0 or later but are not supported by fzf yet and currently print a shell startup warning.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
""
```

**Declared in:** [home-manager/modules/programs/fzf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/fzf.nix)

## `programs.fzf.historyWidget.fish.command`

Shell-specific override for this widget command.

If this is `null`, the global command is used.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
""
```

**Declared in:** [home-manager/modules/programs/fzf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/fzf.nix)

## `programs.fzf.historyWidget.fish.options`

Shell-specific override for this widget's command line options.

If this is `null`, the global options are used.

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Example:**

```nix
[
  "--sort"
  "--exact"
]
```

**Declared in:** [home-manager/modules/programs/fzf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/fzf.nix)

## `programs.fzf.historyWidget.nushell.command`

Shell-specific override for this widget command.

If this is `null`, the global command is used.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
""
```

**Declared in:** [home-manager/modules/programs/fzf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/fzf.nix)

## `programs.fzf.historyWidget.nushell.options`

Shell-specific override for this widget's command line options.

If this is `null`, the global options are used.

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Example:**

```nix
[
  "--sort"
  "--exact"
]
```

**Declared in:** [home-manager/modules/programs/fzf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/fzf.nix)

## `programs.fzf.historyWidget.options`

Command line options for the CTRL-R keybinding.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--sort"
  "--exact"
]
```

**Declared in:** [home-manager/modules/programs/fzf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/fzf.nix)

## `programs.fzf.historyWidget.zsh.command`

Shell-specific override for this widget command.

If this is `null`, the global command is used.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
""
```

**Declared in:** [home-manager/modules/programs/fzf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/fzf.nix)

## `programs.fzf.historyWidget.zsh.options`

Shell-specific override for this widget's command line options.

If this is `null`, the global options are used.

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Example:**

```nix
[
  "--sort"
  "--exact"
]
```

**Declared in:** [home-manager/modules/programs/fzf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/fzf.nix)

## `programs.fzf.tmux.enableShellIntegration`

Whether to enable setting `FZF_TMUX=1` which causes shell integration to use fzf-tmux .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/fzf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/fzf.nix)

## `programs.fzf.tmux.shellIntegrationOptions`

If [`programs.fzf.tmux.enableShellIntegration`](#programsfzftmuxenableshellintegration) is set to `true`, shell integration will use these options for fzf-tmux. See `fzf-tmux --help` for available options.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "-d 40%"
]
```

**Declared in:** [home-manager/modules/programs/fzf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/fzf.nix)
