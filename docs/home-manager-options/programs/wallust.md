---
title: "programs.wallust"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/wallust.html"
license: "MIT"
options: 3
---

# programs.wallust

## `programs.wallust.enable`

Whether to enable Wallust color scheme generator.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/wallust.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/wallust.nix)

## `programs.wallust.package`

The wallust package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.wallust
```

**Declared in:** [home-manager/modules/programs/wallust.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/wallust.nix)

## `programs.wallust.settings`

Configuration written to `$XDG_CONFIG_HOME/wallust/wallust.toml`. See <https://explosion-mental.codeberg.page/wallust/config/> for documentation.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  palette = "softdark";
}
```

**Declared in:** [home-manager/modules/programs/wallust.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/wallust.nix)
