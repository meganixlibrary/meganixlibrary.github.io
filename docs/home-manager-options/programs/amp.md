---
title: "programs.amp"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/amp.html"
license: "MIT"
options: 3
---

# programs.amp

## `programs.amp.enable`

Whether to enable amp.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/amp.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/amp.nix)

## `programs.amp.package`

The amp package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.amp
```

**Declared in:** [home-manager/modules/programs/amp.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/amp.nix)

## `programs.amp.settings`

Configuration settings for amp. All the details can be found here: <https://amp.rs/docs/configuration/>.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  line_length_guide = [
    80
    100
  ];
  line_wrapping = true;
  open_mode = {
    exclusions = [
      "**/.git"
      "**/.svn"
    ];
  };
  soft_tabs = true;
  tab_width = 2;
  theme = "solarized_dark";
}
```

**Declared in:** [home-manager/modules/programs/amp.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/amp.nix)
