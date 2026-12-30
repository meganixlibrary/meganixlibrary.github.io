---
title: "programs.oyui"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/oyui.html"
license: "MIT"
options: 5
---

# programs.oyui

## `programs.oyui.enable`

Whether to enable modern terminal diff editor.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/oyui.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/oyui.nix)

## `programs.oyui.enableJujutsuIntegration`

Whether to enable use oyui as the diff editor for jj.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/oyui.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/oyui.nix)

## `programs.oyui.package`

The oyui package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.oyui
```

**Declared in:** [home-manager/modules/programs/oyui.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/oyui.nix)

## `programs.oyui.config`

Text written to `$XDG_CONFIG_HOME/oyui/config.rn` (`Library/Application Support/oyui/config.rn` on darwin).

**Type:** `null or strings concatenated with "\n"`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/oyui.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/oyui.nix)

## `programs.oyui.configFile`

Path of the config file written to `$XDG_CONFIG_HOME/oyui/config.rn` (`Library/Application Support/oyui/config.rn` on darwin). Ignored when `programs.oyui.config.config` is set.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/oyui.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/oyui.nix)
