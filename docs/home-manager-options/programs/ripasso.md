---
title: "programs.ripasso"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/ripasso.html"
license: "MIT"
options: 3
---

# programs.ripasso

## `programs.ripasso.enable`

Whether to enable ripasso, a TUI for pass, built on Rust.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/ripasso.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ripasso.nix)

## `programs.ripasso.package`

The ripasso-cursive package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.ripasso-cursive
```

**Declared in:** [home-manager/modules/programs/ripasso.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ripasso.nix)

## `programs.ripasso.settings`

Settings to write to `XDG_CONFIG_HOME/ripasso/settings.toml`.

See <https://github.com/cortex/ripasso> for more details.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  stores = {
    default = {
      path = "/home/user/.password";
      pgp_implementation = "gpg";
    };
  };
}
```

**Declared in:** [home-manager/modules/programs/ripasso.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ripasso.nix)
