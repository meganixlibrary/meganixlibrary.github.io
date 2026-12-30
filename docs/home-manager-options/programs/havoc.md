---
title: "programs.havoc"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/havoc.html"
license: "MIT"
options: 3
---

# programs.havoc

## `programs.havoc.enable`

Whether to enable Havoc terminal.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/havoc.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/havoc.nix)

## `programs.havoc.package`

The havoc package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.havoc
```

**Declared in:** [home-manager/modules/programs/havoc.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/havoc.nix)

## `programs.havoc.settings`

Configuration written to `$XDG_CONFIG_HOME/havoc.cfg`. See <https://raw.githubusercontent.com/ii8/havoc/master/havoc.cfg> for a list of available options.

**Type:** `attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  child.program = "bash";
  window.opacity = 240;
  window.margin = no;
  terminal = {
    rows = 80;
    columns = 24;
    scrollback = 2000;
  };
  bind = {
    "C-S-c" = "copy";
    "C-S-v" = "paste";
    "C-S-r" = "reset";
    "C-S-Delete" = "hard reset";
    "C-S-j" = "scroll down";
    "C-S-k" = "scroll up";
    "C-S-Page_Down" = "scroll down page";
    "C-S-Page_Up" = "scroll up page";
    "C-S-End" = "scroll to bottom";
    "C-S-Home" = "scroll to top";
  };
}
```

**Declared in:** [home-manager/modules/programs/havoc.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/havoc.nix)
