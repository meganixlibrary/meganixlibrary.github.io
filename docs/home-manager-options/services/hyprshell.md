---
title: "services.hyprshell"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/hyprshell.html"
license: "MIT"
options: 7
---

# services.hyprshell

## `services.hyprshell.enable`

Whether to enable hyprshell.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/hyprshell.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/hyprshell.nix)

## `services.hyprshell.package`

The hyprshell package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.hyprshell
```

**Declared in:** [home-manager/modules/services/hyprshell.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/hyprshell.nix)

## `services.hyprshell.settings`

Configuration settings for hyprshell. All the available options can be found here: <https://github.com/H3rmt/hyprshell/blob/hyprshell-release/docs/CONFIGURE.md#config-options>

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/services/hyprshell.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/hyprshell.nix)

## `services.hyprshell.style`

CSS file for customizing hyprshell. All the available options can be found here: <https://github.com/H3rmt/hyprshell/blob/hyprshell-release/docs/CONFIGURE.md#css>

**Type:** `absolute path or strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [home-manager/modules/services/hyprshell.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/hyprshell.nix)

## `services.hyprshell.systemd.enable`

Whether to enable the hyprshell Systemd service.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/hyprshell.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/hyprshell.nix)

## `services.hyprshell.systemd.args`

Arguments to pass to the hyprshell service

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"-vv"
```

**Declared in:** [home-manager/modules/services/hyprshell.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/hyprshell.nix)

## `services.hyprshell.systemd.target`

The Systemd target that will start the hyprshell service

**Type:** `string`

**Default:**

```nix
config.wayland.systemd.target
```

**Declared in:** [home-manager/modules/services/hyprshell.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/hyprshell.nix)
