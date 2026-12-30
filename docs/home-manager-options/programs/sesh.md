---
title: "programs.sesh"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/sesh.html"
license: "MIT"
options: 9
---

# programs.sesh

## `programs.sesh.enable`

Whether to enable the sesh terminal session manager.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/sesh.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sesh.nix)

## `programs.sesh.enableAlias`

Whether to enable a shell alias `s` to quickly launch sessions.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/sesh.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sesh.nix)

## `programs.sesh.enableTmuxIntegration`

Enable Tmux integration with sesh.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/sesh.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sesh.nix)

## `programs.sesh.package`

The sesh package to use. When set to `null`, sesh must be available on PATH for the shell alias and Tmux integration.

**Type:** `null or package`

**Default:**

```nix
pkgs.sesh
```

**Declared in:** [home-manager/modules/programs/sesh.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sesh.nix)

## `programs.sesh.fzfPackage`

The fzf package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.fzf
```

**Declared in:** [home-manager/modules/programs/sesh.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sesh.nix)

## `programs.sesh.icons`

Display icons next to results (`--icons` argument).

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/sesh.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sesh.nix)

## `programs.sesh.settings`

Configuration for sesh, written to `~/.config/sesh/sesh.toml`.

See the [sesh documentation](https://github.com/joshmedeski/sesh#configuration) for available options.

**Type:** `open submodule of (TOML value)`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/sesh.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sesh.nix)

## `programs.sesh.tmuxKey`

Keybinding for invoking sesh in Tmux.

**Type:** `string`

**Default:**

```nix
"s"
```

**Declared in:** [home-manager/modules/programs/sesh.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sesh.nix)

## `programs.sesh.zoxidePackage`

The zoxide package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.zoxide
```

**Declared in:** [home-manager/modules/programs/sesh.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sesh.nix)
