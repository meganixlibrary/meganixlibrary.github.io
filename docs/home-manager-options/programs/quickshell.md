---
title: "programs.quickshell"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/quickshell.html"
license: "MIT"
options: 6
---

# programs.quickshell

## `programs.quickshell.enable`

Whether to enable quickshell, a flexible QtQuick-based desktop shell toolkit..

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/quickshell.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/quickshell.nix)

## `programs.quickshell.package`

The quickshell package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.quickshell
```

**Declared in:** [home-manager/modules/programs/quickshell.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/quickshell.nix)

## `programs.quickshell.activeConfig`

The name of the config to use.

If `null`, quickshell will attempt to use a config located in `$XDG_CONFIG_HOME/quickshell` instead of one of the named sub-directories.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/quickshell.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/quickshell.nix)

## `programs.quickshell.configs`

A set of configs to include in the quickshell config directory. The key is the name of the config.

The configuration that quickshell should use can be specified with the `activeConfig` option.

**Type:** `attribute set of absolute path`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/quickshell.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/quickshell.nix)

## `programs.quickshell.systemd.enable`

Whether to enable quickshell systemd service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/quickshell.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/quickshell.nix)

## `programs.quickshell.systemd.target`

The systemd target that will automatically start quickshell.

If you set this to a WM-specific target, make sure that systemd integration for that WM is enabled (e.g. `wayland.windowManager.hyprland.systemd.enable`). **This is typically true by default**.

**Type:** `string`

**Default:**

```nix
config.wayland.systemd.target
```

**Example:**

```nix
"hyprland-session.target"
```

**Declared in:** [home-manager/modules/programs/quickshell.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/quickshell.nix)
