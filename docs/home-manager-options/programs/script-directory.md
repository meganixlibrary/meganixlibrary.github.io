---
title: "programs.script-directory"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/script-directory.html"
license: "MIT"
options: 3
---

# programs.script-directory

## `programs.script-directory.enable`

Whether to enable script-directory.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/script-directory.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/script-directory.nix)

## `programs.script-directory.package`

The script-directory package to use.

**Type:** `package`

**Default:**

```nix
pkgs.script-directory
```

**Declared in:** [home-manager/modules/programs/script-directory.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/script-directory.nix)

## `programs.script-directory.settings`

script-directory config, for options take a look at the [documentation](https://github.com/ianthehenry/sd#options)

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  SD_ROOT = "${config.home.homeDirectory}/.sd";
  SD_EDITOR = "nvim";
  SD_CAT = "lolcat";
}
```

**Declared in:** [home-manager/modules/programs/script-directory.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/script-directory.nix)
