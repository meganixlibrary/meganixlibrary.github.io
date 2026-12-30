---
title: "programs.tmux"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.tmux"
license: "MIT"
options: 19
---

# programs.tmux

## `programs.tmux.enable`

Whenever to configure `tmux` system-wide.

**Type:** `boolean`

**Default:**

```nix
false
```

**Related packages:**

- [`pkgs.tmux`](https://search.nixos.org/packages?show=tmux&sort=relevance&query=tmux)

**Declared in:** [nixos/modules/programs/tmux.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/tmux.nix)

## `programs.tmux.package`

The tmux package to use.

**Type:** `package`

**Default:**

```nix
pkgs.tmux
```

**Declared in:** [nixos/modules/programs/tmux.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/tmux.nix)

## `programs.tmux.aggressiveResize`

Resize the window to the size of the smallest session for which it is the current window.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/programs/tmux.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/tmux.nix)

## `programs.tmux.baseIndex`

Base index for windows and panes.

**Type:** `signed integer`

**Default:**

```nix
0
```

**Example:**

```nix
1
```

**Declared in:** [nixos/modules/programs/tmux.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/tmux.nix)

## `programs.tmux.clock24`

Use 24 hour clock.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/programs/tmux.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/tmux.nix)

## `programs.tmux.customPaneNavigationAndResize`

Override the hjkl and HJKL bindings for pane navigation and resizing in VI mode.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/programs/tmux.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/tmux.nix)

## `programs.tmux.escapeTime`

Time in milliseconds for which tmux waits after an escape is input.

**Type:** `signed integer`

**Default:**

```nix
500
```

**Example:**

```nix
0
```

**Declared in:** [nixos/modules/programs/tmux.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/tmux.nix)

## `programs.tmux.extraConfig`

Additional contents of /etc/tmux.conf, to be run after sourcing plugins.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/programs/tmux.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/tmux.nix)

## `programs.tmux.extraConfigBeforePlugins`

Additional contents of /etc/tmux.conf, to be run before sourcing plugins.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/programs/tmux.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/tmux.nix)

## `programs.tmux.historyLimit`

Maximum number of lines held in window history.

**Type:** `signed integer`

**Default:**

```nix
2000
```

**Example:**

```nix
5000
```

**Declared in:** [nixos/modules/programs/tmux.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/tmux.nix)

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

**Declared in:** [nixos/modules/programs/tmux.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/tmux.nix)

## `programs.tmux.newSession`

Automatically spawn a session if trying to attach and none are running.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/programs/tmux.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/tmux.nix)

## `programs.tmux.plugins`

List of plugins to install.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ pkgs.tmuxPlugins.nord ]
```

**Declared in:** [nixos/modules/programs/tmux.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/tmux.nix)

## `programs.tmux.resizeAmount`

Number of lines/columns when resizing.

**Type:** `signed integer`

**Default:**

```nix
5
```

**Example:**

```nix
10
```

**Declared in:** [nixos/modules/programs/tmux.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/tmux.nix)

## `programs.tmux.reverseSplit`

Reverse the window split shortcuts.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/programs/tmux.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/tmux.nix)

## `programs.tmux.secureSocket`

Store tmux socket under /run, which is more secure than /tmp, but as a downside it doesn't survive user logout.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/programs/tmux.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/tmux.nix)

## `programs.tmux.shortcut`

Ctrl following by this key is used as the main shortcut.

**Type:** `string`

**Default:**

```nix
"b"
```

**Example:**

```nix
"a"
```

**Declared in:** [nixos/modules/programs/tmux.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/tmux.nix)

## `programs.tmux.terminal`

Set the \$TERM variable. Use tmux-direct if italics or 24bit true color support is needed.

**Type:** `string`

**Default:**

```nix
"screen"
```

**Example:**

```nix
"screen-256color"
```

**Declared in:** [nixos/modules/programs/tmux.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/tmux.nix)

## `programs.tmux.withUtempter`

Whether to enable libutempter for tmux. This is required so that tmux can write to /var/run/utmp (which can be queried with `who` to display currently connected user sessions). Note, this will add a guid wrapper for the group utmp!

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/programs/tmux.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/tmux.nix)
