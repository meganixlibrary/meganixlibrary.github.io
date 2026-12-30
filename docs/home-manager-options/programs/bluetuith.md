---
title: "programs.bluetuith"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/bluetuith.html"
license: "MIT"
options: 3
---

# programs.bluetuith

## `programs.bluetuith.enable`

Whether to enable Bluetuith.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/bluetuith.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/bluetuith.nix)

## `programs.bluetuith.package`

The bluetuith package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.bluetuith
```

**Declared in:** [home-manager/modules/programs/bluetuith.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/bluetuith.nix)

## `programs.bluetuith.settings`

Configuration written to `$XDG_CONFIG_HOME/bluetuith/bluetuith.conf`.

See <https://bluetuith-org.github.io/bluetuith/Configuration.html> for details.

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  adapter = "hci0";
  keybindings = {
    Menu = "Alt+m";
  };
  receive-dir = "/home/user/files";
  theme = {
    Adapter = "red";
  };
}
```

**Declared in:** [home-manager/modules/programs/bluetuith.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/bluetuith.nix)
