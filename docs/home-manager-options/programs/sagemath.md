---
title: "programs.sagemath"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/sagemath.html"
license: "MIT"
options: 5
---

# programs.sagemath

## `programs.sagemath.enable`

Whether to enable SageMath, a mathematics software system.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/sagemath.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sagemath.nix)

## `programs.sagemath.package`

The sage package to use. The SageMath package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.sage
```

**Declared in:** [home-manager/modules/programs/sagemath.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sagemath.nix)

## `programs.sagemath.configDir`

Directory where the `sage.init` file will be stored. Note that the upstream default is `~/.sage`, but our default is to follow XDG.

**Type:** `string`

**Default:**

```nix
${config.xdg.configHome}/sage
```

**Declared in:** [home-manager/modules/programs/sagemath.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sagemath.nix)

## `programs.sagemath.dataDir`

Location for `DOT_SAGE`. Note that the upstream default is `~/.sage`, but our default is to follow XDG.

**Type:** `string`

**Default:**

```nix
${config.xdg.dataHome}/sage
```

**Declared in:** [home-manager/modules/programs/sagemath.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sagemath.nix)

## `programs.sagemath.initScript`

Contents of the `init.sage` file that is loaded on startup.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
"%colors linux"
```

**Declared in:** [home-manager/modules/programs/sagemath.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sagemath.nix)
