---
title: "programs.less"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.less"
license: "MIT"
options: 10
---

# programs.less

## `programs.less.enable`

Whether to enable less, a file pager.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/less.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/less.nix)

## `programs.less.package`

The less package to use.

**Type:** `package`

**Default:**

```nix
pkgs.less
```

**Declared in:** [nixos/modules/programs/less.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/less.nix)

## `programs.less.clearDefaultCommands`

Clear all default commands. You should remember to set the quit key. Otherwise you will not be able to leave less without killing it.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/programs/less.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/less.nix)

## `programs.less.commands`

Defines new command keys.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  h = "noaction 5\\e(";
  l = "noaction 5\\e)";
}
```

**Declared in:** [nixos/modules/programs/less.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/less.nix)

## `programs.less.configFile`

Path to lesskey configuration file.

`configFile` takes precedence over `commands`, `clearDefaultCommands`, `lineEditingKeys`, and `envVariables`.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"${pkgs.my-configs}/lesskey"
```

**Declared in:** [nixos/modules/programs/less.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/less.nix)

## `programs.less.defaultPager`

Whether to enable less as the default pager.

**Type:** `boolean`

**Default:**

```nix
config.programs.less.enable
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/less.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/less.nix)

## `programs.less.envVariables`

Defines environment variables.

**Type:** `attribute set of string`

**Default:**

```nix
{
  LESS = "-R";
}
```

**Example:**

```nix
{
  LESS = "--quit-if-one-screen";
}
```

**Declared in:** [nixos/modules/programs/less.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/less.nix)

## `programs.less.lessclose`

When less closes a file opened in such a way, it will call another program, called the input postprocessor, which may perform any desired clean-up action (such as deleting the replacement file created by LESSOPEN).

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/programs/less.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/less.nix)

## `programs.less.lessopen`

Before less opens a file, it first gives your input preprocessor a chance to modify the way the contents of the file are displayed.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"|${pkgs.lesspipe}/bin/lesspipe.sh %s"
```

**Declared in:** [nixos/modules/programs/less.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/less.nix)

## `programs.less.lineEditingKeys`

Defines new line-editing keys.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  e = "abort";
}
```

**Declared in:** [nixos/modules/programs/less.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/less.nix)
