---
title: "programs.powerline-go"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/powerline-go.html"
license: "MIT"
options: 8
---

# programs.powerline-go

## `programs.powerline-go.enable`

Whether to enable Powerline-go, a beautiful and useful low-latency prompt for your shell.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/powerline-go.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/powerline-go.nix)

## `programs.powerline-go.package`

The powerline-go package to use.

**Type:** `package`

**Default:**

```nix
pkgs.powerline-go
```

**Declared in:** [home-manager/modules/programs/powerline-go.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/powerline-go.nix)

## `programs.powerline-go.extraUpdatePS1`

Shell code to execute after the prompt is set.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
''
  PS1=$PS1"NixOS> ";
''
```

**Declared in:** [home-manager/modules/programs/powerline-go.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/powerline-go.nix)

## `programs.powerline-go.modules`

List of module names to load. The list of all available modules as well as the choice of default ones are at <https://github.com/justjanne/powerline-go>.

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Example:**

```nix
[
  "host"
  "ssh"
  "cwd"
  "gitlite"
  "jobs"
  "exit"
]
```

**Declared in:** [home-manager/modules/programs/powerline-go.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/powerline-go.nix)

## `programs.powerline-go.modulesRight`

List of module names to load to be displayed on the right side. Currently not supported by bash. Specifying a value for this option will force powerline-go to use the eval format to set the prompt.

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Example:**

```nix
[
  "host"
  "venv"
  "git"
]
```

**Declared in:** [home-manager/modules/programs/powerline-go.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/powerline-go.nix)

## `programs.powerline-go.newline`

Set to true if the prompt should be on a line of its own.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/powerline-go.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/powerline-go.nix)

## `programs.powerline-go.pathAliases`

Pairs of full-path and corresponding desired short name. You may use '~' to represent your home directory but you should protect it to avoid shell substitution.

**Type:** `null or (attribute set of string)`

**Default:**

```nix
null
```

**Example:**

```nix
{
  "\\~/projects/home-manager" = "prj:home-manager";
}
```

**Declared in:** [home-manager/modules/programs/powerline-go.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/powerline-go.nix)

## `programs.powerline-go.settings`

This can be any key/value pair as described in <https://github.com/justjanne/powerline-go>.

**Type:** `attribute set of (boolean or signed integer or string or list of string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  cwd-max-depth = 7;
  hostname-only-if-ssh = true;
  ignore-repos = [
    "/home/me/big-project"
    "/home/me/huge-project"
  ];
  numeric-exit-codes = true;
}
```

**Declared in:** [home-manager/modules/programs/powerline-go.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/powerline-go.nix)
