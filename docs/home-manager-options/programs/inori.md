---
title: "programs.inori"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/inori.html"
license: "MIT"
options: 3
---

# programs.inori

## `programs.inori.enable`

Whether to enable inori.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/inori.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/inori.nix)

## `programs.inori.package`

The inori package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.inori
```

**Declared in:** [home-manager/modules/programs/inori.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/inori.nix)

## `programs.inori.settings`

Configuration written to `$XDG_CONFIG_HOME/inori/config.toml`.

See <https://github.com/eshrh/inori/blob/master/CONFIGURATION.md> for available options.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  dvorak_keybindings = true;
  seek_seconds = 10;
}
```

**Declared in:** [home-manager/modules/programs/inori.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/inori.nix)
