---
title: "programs.imv"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/imv.html"
license: "MIT"
options: 3
---

# programs.imv

## `programs.imv.enable`

Whether to enable imv: a command line image viewer intended for use with tiling window managers.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/imv.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/imv.nix)

## `programs.imv.package`

The imv package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.imv
```

**Declared in:** [home-manager/modules/programs/imv.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/imv.nix)

## `programs.imv.settings`

Configuration options for imv. See `imv(5)`.

**Type:** `attribute set of attribute set of (boolean or signed integer or string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  aliases = {
    x = "close";
  };
  options = {
    background = "ffffff";
  };
}
```

**Declared in:** [home-manager/modules/programs/imv.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/imv.nix)
