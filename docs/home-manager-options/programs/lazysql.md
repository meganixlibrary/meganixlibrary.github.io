---
title: "programs.lazysql"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/lazysql.html"
license: "MIT"
options: 3
---

# programs.lazysql

## `programs.lazysql.enable`

Whether to enable lazysql.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/lazysql.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/lazysql.nix)

## `programs.lazysql.package`

The lazysql package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.lazysql
```

**Declared in:** [home-manager/modules/programs/lazysql.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/lazysql.nix)

## `programs.lazysql.settings`

Configuration settings for lazysql.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/lazysql.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/lazysql.nix)
