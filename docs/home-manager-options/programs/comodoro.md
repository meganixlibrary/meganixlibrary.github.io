---
title: "programs.comodoro"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/comodoro.html"
license: "MIT"
options: 3
---

# programs.comodoro

## `programs.comodoro.enable`

Whether to enable Comodoro, a CLI to manage your time.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/comodoro.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/comodoro.nix)

## `programs.comodoro.package`

The comodoro package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.comodoro
```

**Declared in:** [home-manager/modules/programs/comodoro.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/comodoro.nix)

## `programs.comodoro.settings`

Comodoro configuration. See <https://pimalaya.org/comodoro/cli/configuration/> for supported values.

**Type:** `open submodule of (TOML value)`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/comodoro.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/comodoro.nix)
