---
title: "programs.concord"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/concord.html"
license: "MIT"
options: 5
---

# programs.concord

## `programs.concord.enable`

Whether to enable Feature-rich TUI client for Discord.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/concord.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/concord.nix)

## `programs.concord.package`

The concord-tui package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.concord-tui
```

**Declared in:** [home-manager/modules/programs/concord.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/concord.nix)

## `programs.concord.keymapSettings`

Concord keymap configuration. See <https://github.com/chojs23/concord/blob/main/docs/keymap-options.md> for supported values.

**Type:** `open submodule of (TOML value)`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/concord.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/concord.nix)

## `programs.concord.settings`

Concord configuration. See <https://github.com/chojs23/concord/blob/main/src/config/options.rs> for supported values.

**Type:** `open submodule of (TOML value)`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/concord.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/concord.nix)

## `programs.concord.themeSettings`

Concord theme configuration. See <https://github.com/chojs23/concord/blob/main/docs/theme-options.md> for supported values.

**Type:** `open submodule of (TOML value)`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/concord.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/concord.nix)
