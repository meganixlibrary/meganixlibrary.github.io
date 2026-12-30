---
title: "programs.pyenv"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/pyenv.html"
license: "MIT"
options: 6
---

# programs.pyenv

## `programs.pyenv.enable`

Whether to enable pyenv.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/pyenv.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/pyenv.nix)

## `programs.pyenv.enableBashIntegration`

Whether to enable Bash integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableBashIntegration`](../home.md#homeshellenablebashintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/pyenv.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/pyenv.nix)

## `programs.pyenv.enableFishIntegration`

Whether to enable Fish integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableFishIntegration`](../home.md#homeshellenablefishintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/pyenv.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/pyenv.nix)

## `programs.pyenv.enableZshIntegration`

Whether to enable Zsh integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableZshIntegration`](../home.md#homeshellenablezshintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/pyenv.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/pyenv.nix)

## `programs.pyenv.package`

The pyenv package to use.

**Type:** `package`

**Default:**

```nix
pkgs.pyenv
```

**Declared in:** [home-manager/modules/programs/pyenv.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/pyenv.nix)

## `programs.pyenv.rootDirectory`

The pyenv root directory (`PYENV_ROOT`).

> **Note:** This deviates from upstream, which uses `$HOME/.pyenv`. The default path in Home Manager is set according to the XDG base directory specification.

**Type:** `absolute path`

**Default:**

```nix
"\${config.xdg.dataHome}/pyenv"
```

**Declared in:** [home-manager/modules/programs/pyenv.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/pyenv.nix)
