---
title: "programs.pqiv"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/pqiv.html"
license: "MIT"
options: 4
---

# programs.pqiv

## `programs.pqiv.enable`

Whether to enable pqiv image viewer.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/pqiv.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/pqiv.nix)

## `programs.pqiv.package`

The pqiv package to use.

**Type:** `package`

**Default:**

```nix
pkgs.pqiv
```

**Declared in:** [home-manager/modules/programs/pqiv.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/pqiv.nix)

## `programs.pqiv.extraConfig`

Extra lines to be added to `$XDG_CONFIG_HOME/pqivrc`. See `pqiv(1)` for a list of available options.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
[actions]
set_cursor_auto_hide(1)

[keybindings]
t { montage_mode_enter() }
@MONTAGE {
  t { montage_mode_return_cancel() }
}
```

**Declared in:** [home-manager/modules/programs/pqiv.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/pqiv.nix)

## `programs.pqiv.settings`

Configuration written to `$XDG_CONFIG_HOME/pqivrc`. See `pqiv(1)` for a list of available options.

**Type:** `attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  options = {
    lazy-load = true;
    hide-info-box = true;
    background-pattern = "black";
    thumbnail-size = "256x256";
    command-1 = "thunar";
  };
};
```

**Declared in:** [home-manager/modules/programs/pqiv.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/pqiv.nix)
