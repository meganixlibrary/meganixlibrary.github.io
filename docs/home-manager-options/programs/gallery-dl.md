---
title: "programs.gallery-dl"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/gallery-dl.html"
license: "MIT"
options: 3
---

# programs.gallery-dl

## `programs.gallery-dl.enable`

Whether to enable gallery-dl.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/gallery-dl.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gallery-dl.nix)

## `programs.gallery-dl.package`

The gallery-dl package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.gallery-dl
```

**Declared in:** [home-manager/modules/programs/gallery-dl.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gallery-dl.nix)

## `programs.gallery-dl.settings`

Configuration written to `$XDG_CONFIG_HOME/gallery-dl/config.json`. See <https://github.com/mikf/gallery-dl#configuration> for supported values.

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  extractor = {
    base-directory = "~/Downloads";
  };
}
```

**Declared in:** [home-manager/modules/programs/gallery-dl.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gallery-dl.nix)
