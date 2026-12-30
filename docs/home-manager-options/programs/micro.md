---
title: "programs.micro"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/micro.html"
license: "MIT"
options: 3
---

# programs.micro

## `programs.micro.enable`

Whether to enable micro, a terminal-based text editor.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/micro.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/micro.nix)

## `programs.micro.package`

The micro package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.micro
```

**Declared in:** [home-manager/modules/programs/micro.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/micro.nix)

## `programs.micro.settings`

Configuration written to `$XDG_CONFIG_HOME/micro/settings.json`. See <https://github.com/zyedidia/micro/blob/master/runtime/help/options.md> for supported values.

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  autosu = false;
  cursorline = false;
}
```

**Declared in:** [home-manager/modules/programs/micro.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/micro.nix)
