---
title: "programs.iamb"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/iamb.html"
license: "MIT"
options: 3
---

# programs.iamb

## `programs.iamb.enable`

Whether to enable iamb.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/iamb.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/iamb.nix)

## `programs.iamb.package`

The iamb package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.iamb
```

**Declared in:** [home-manager/modules/programs/iamb.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/iamb.nix)

## `programs.iamb.settings`

Configuration written to `$XDG_CONFIG_HOME/iamb/config.toml`.

See <https://iamb.chat/configure.html> for the full list of options.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  default_profile = "personal";
  settings = {
    image_preview = {
      protocol = {
        size = {
          height = 10;
          width = 66;
        };
        type = "kitty";
      };
    };
    notifications = {
      enabled = true;
    };
  };
}
```

**Declared in:** [home-manager/modules/programs/iamb.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/iamb.nix)
