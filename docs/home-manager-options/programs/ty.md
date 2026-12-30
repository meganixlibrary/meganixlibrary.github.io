---
title: "programs.ty"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/ty.html"
license: "MIT"
options: 3
---

# programs.ty

## `programs.ty.enable`

Whether to enable ty.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/ty.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ty.nix)

## `programs.ty.package`

The ty package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.ty
```

**Declared in:** [home-manager/modules/programs/ty.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ty.nix)

## `programs.ty.settings`

Configuration written to `$XDG_CONFIG_HOME/ty/ty.toml`. See <https://docs.astral.sh/ty/configuration/> and <https://docs.astral.sh/ty/reference/configuration/> for more information.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  rules = {
    index-out-of-bounds = "ignore";
  };
}
```

**Declared in:** [home-manager/modules/programs/ty.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ty.nix)
