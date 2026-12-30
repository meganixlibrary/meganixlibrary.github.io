---
title: "programs.ncspot"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/ncspot.html"
license: "MIT"
options: 3
---

# programs.ncspot

## `programs.ncspot.enable`

Whether to enable ncspot.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/ncspot.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ncspot.nix)

## `programs.ncspot.package`

The ncspot package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.ncspot
```

**Declared in:** [home-manager/modules/programs/ncspot.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ncspot.nix)

## `programs.ncspot.settings`

Configuration written to `$XDG_CONFIG_HOME/ncspot/config.toml`.

See <https://github.com/hrkfdn/ncspot#configuration> for the full list of options.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  gapless = true;
  shuffle = true;
}
```

**Declared in:** [home-manager/modules/programs/ncspot.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ncspot.nix)
