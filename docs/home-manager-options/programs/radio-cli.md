---
title: "programs.radio-cli"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/radio-cli.html"
license: "MIT"
options: 3
---

# programs.radio-cli

## `programs.radio-cli.enable`

Whether to enable radio-cli.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/radio-cli.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/radio-cli.nix)

## `programs.radio-cli.package`

The radio-cli package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.radio-cli
```

**Declared in:** [home-manager/modules/programs/radio-cli.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/radio-cli.nix)

## `programs.radio-cli.settings`

Configuration settings for radio-cli. For an example config, refer to: <https://github.com/margual56/radio-cli/blob/main/config.json>

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  config_version = "2.3.0";
  country = "ES";
  data = [
    {
      station = "lofi";
      url = "https://www.youtube.com/live/jfKfPfyJRdk?si=WDl-XdfuhxBfe6XN";
    }
  ];
  max_lines = 7;
}
```

**Declared in:** [home-manager/modules/programs/radio-cli.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/radio-cli.nix)
