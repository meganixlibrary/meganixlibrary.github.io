---
title: "programs.i3bar-river"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/i3bar-river.html"
license: "MIT"
options: 3
---

# programs.i3bar-river

## `programs.i3bar-river.enable`

Whether to enable i3bar-river.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/i3bar-river.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/i3bar-river.nix)

## `programs.i3bar-river.package`

The i3bar-river package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.i3bar-river
```

**Declared in:** [home-manager/modules/programs/i3bar-river.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/i3bar-river.nix)

## `programs.i3bar-river.settings`

Configuration settings for i3bar-river. All available options can be found here: <https://github.com/MaxVerevkin/i3bar-river?tab=readme-ov-file#configuration>.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  background = "#282828ff";
  color = "#ffffffff";
  font = "monospace 10";
  height = 24;
  margin_bottom = 0;
  margin_left = 0;
  margin_top = 0;
  separator = "#9a8a62ff";
  "wm.river" = {
    max_tag = 0;
  };
}
```

**Declared in:** [home-manager/modules/programs/i3bar-river.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/i3bar-river.nix)
