---
title: "programs.bashmount"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/bashmount.html"
license: "MIT"
options: 3
---

# programs.bashmount

## `programs.bashmount.enable`

Whether to enable bashmount.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/bashmount.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/bashmount.nix)

## `programs.bashmount.package`

The bashmount package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.bashmount
```

**Declared in:** [home-manager/modules/programs/bashmount.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/bashmount.nix)

## `programs.bashmount.extraConfig`

Configuration written to `$XDG_CONFIG_HOME/bashmount/config`. Look at <https://github.com/jamielinux/bashmount/blob/master/bashmount.conf> for explanation about possible values.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [home-manager/modules/programs/bashmount.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/bashmount.nix)
