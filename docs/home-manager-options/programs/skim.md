---
title: "programs.skim"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/skim.html"
license: "MIT"
options: 12
---

# programs.skim

## `programs.skim.enable`

Whether to enable skim - a command-line fuzzy finder.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/skim.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/skim.nix)

## `programs.skim.enableBashIntegration`

Whether to enable Bash integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableBashIntegration`](../home.md#homeshellenablebashintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/skim.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/skim.nix)

## `programs.skim.enableFishIntegration`

Whether to enable Fish integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableFishIntegration`](../home.md#homeshellenablefishintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/skim.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/skim.nix)

## `programs.skim.enableZshIntegration`

Whether to enable Zsh integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableZshIntegration`](../home.md#homeshellenablezshintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/skim.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/skim.nix)

## `programs.skim.package`

The skim package to use.

**Type:** `package`

**Default:**

```nix
pkgs.skim
```

**Declared in:** [home-manager/modules/programs/skim.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/skim.nix)

## `programs.skim.changeDirWidgetCommand`

The command that gets executed as the source for skim for the ALT-C keybinding.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"fd --type d"
```

**Declared in:** [home-manager/modules/programs/skim.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/skim.nix)

## `programs.skim.changeDirWidgetOptions`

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

**Declared in:** [home-manager/modules/programs/skim.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/skim.nix)

## `programs.skim.defaultCommand`

The command that gets executed as the default source for skim when running.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"fd --type f"
```

**Declared in:** [home-manager/modules/programs/skim.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/skim.nix)

## `programs.skim.defaultOptions`

Extra command line options given to skim by default.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--height 40%"
  "--prompt ⟫"
]
```

**Declared in:** [home-manager/modules/programs/skim.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/skim.nix)

## `programs.skim.fileWidgetCommand`

The command that gets executed as the source for skim for the CTRL-T keybinding.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"fd --type f"
```

**Declared in:** [home-manager/modules/programs/skim.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/skim.nix)

## `programs.skim.fileWidgetOptions`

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

**Declared in:** [home-manager/modules/programs/skim.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/skim.nix)

## `programs.skim.historyWidgetOptions`

Command line options for the CTRL-R keybinding.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--tac"
  "--exact"
]
```

**Declared in:** [home-manager/modules/programs/skim.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/skim.nix)
