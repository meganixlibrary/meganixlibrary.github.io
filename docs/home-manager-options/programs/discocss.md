---
title: "programs.discocss"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/discocss.html"
license: "MIT"
options: 5
---

# programs.discocss

## `programs.discocss.enable`

Whether to enable discocss, a tiny Discord CSS injector for Linux and MacOS.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/discocss.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/discocss.nix)

## `programs.discocss.package`

The discocss package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.discocss
```

**Declared in:** [home-manager/modules/programs/discocss.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/discocss.nix)

## `programs.discocss.css`

The custom CSS for discocss to use.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [home-manager/modules/programs/discocss.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/discocss.nix)

## `programs.discocss.discordAlias`

Whether to alias discocss to discord.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/discocss.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/discocss.nix)

## `programs.discocss.discordPackage`

The discord package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.discord
```

**Declared in:** [home-manager/modules/programs/discocss.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/discocss.nix)
