---
title: "programs.andcli"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/andcli.html"
license: "MIT"
options: 4
---

# programs.andcli

## `programs.andcli.enable`

Whether to enable andcli.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/andcli.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/andcli.nix)

## `programs.andcli.package`

The andcli package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.andcli
```

**Declared in:** [home-manager/modules/programs/andcli.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/andcli.nix)

## `programs.andcli.mutableSettings`

Whether to merge settings into a writable configuration file during activation. Settings declared here take precedence; other settings are preserved. Removing a setting here does not remove it from the file. Comments and formatting are not preserved.

When switching back to immutable settings, the writable file uses Home Manager's normal collision and backup handling.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/andcli.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/andcli.nix)

## `programs.andcli.settings`

Configuration settings for andcli. All the details can be found here: <https://github.com/tjblackheart/andcli/blob/7de13cc933eeb23d53558f76fefef226bd531c2c/internal/config/config.go#L16>

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  options = {
    show_tokens = true;
    show_usernames = false;
  };
}
```

**Declared in:** [home-manager/modules/programs/andcli.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/andcli.nix)
