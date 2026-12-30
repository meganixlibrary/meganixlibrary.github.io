---
title: "programs.secretspec"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/secretspec.html"
license: "MIT"
options: 3
---

# programs.secretspec

## `programs.secretspec.enable`

Whether to enable secretspec.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/secretspec.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/secretspec.nix)

## `programs.secretspec.package`

The secretspec package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.secretspec
```

**Declared in:** [home-manager/modules/programs/secretspec.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/secretspec.nix)

## `programs.secretspec.settings`

Configuration written to `$XDG_CONFIG_HOME/secretspec/config.toml`.

See <https://secretspec.dev/reference/cli/#config-global-show> for available options and documentation.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  defaults = {
    profile = "default";
    provider = "keyring";
    providers = {
      dotenv = "dotenv://";
    };
  };
}
```

**Declared in:** [home-manager/modules/programs/secretspec.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/secretspec.nix)
