---
title: "programs.fish"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.fish"
license: "MIT"
options: 17
---

# programs.fish

## `programs.fish.enable`

Whether to configure fish as an interactive shell.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/programs/fish.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/fish.nix)

## `programs.fish.package`

The fish package to use.

**Type:** `package`

**Default:**

```nix
pkgs.fish
```

**Declared in:** [nixos/modules/programs/fish.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/fish.nix)

## `programs.fish.extraCompletionPackages`

Additional packages to generate completions from, if [`programs.fish.generateCompletions`](#programsfishgeneratecompletions) is enabled.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
config.users.users.alice.packages
```

**Declared in:** [nixos/modules/programs/fish.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/fish.nix)

## `programs.fish.generateCompletions`

Whether to enable generating completion files from man pages.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [nixos/modules/programs/fish.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/fish.nix)

## `programs.fish.interactiveShellInit`

Shell script code called during interactive fish shell initialisation.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/programs/fish.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/fish.nix)

## `programs.fish.loginShellInit`

Shell script code called during fish login shell initialisation.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/programs/fish.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/fish.nix)

## `programs.fish.promptInit`

Shell script code used to initialise fish prompt.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/programs/fish.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/fish.nix)

## `programs.fish.shellAbbrs`

Set of fish abbreviations.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  gco = "git checkout";
  npu = "nix-prefetch-url";
}
```

**Declared in:** [nixos/modules/programs/fish.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/fish.nix)

## `programs.fish.shellAliases`

Set of aliases for fish shell, which overrides [`environment.shellAliases`](../environment.md#environmentshellaliases). See [`environment.shellAliases`](../environment.md#environmentshellaliases) for an option format description.

**Type:** `attribute set of (null or string or absolute path)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/programs/fish.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/fish.nix)

## `programs.fish.shellFunctions`

A set of fish functions, with the attribute name being the function name. Function names cannot be reserved words or have spaces. These are elements of fish syntax or builtin commands which are essential for the operations of the shell.

See the documentation for [fish functions](https://fishshell.com/docs/current/cmds/function.html) for further information.

**Type:** `attribute set of (submodule)`

**Example:**

```nix
{
  ll = {
    body = "ls -l $argv";
  };
  mcd = {
    body = ''
      command mkdir $argv
      if test $status = 0
        switch $argv[(count $argv)]
          case '-*'
      
          case '*'
            cd $argv[(count $argv)]
            return
        end
      end
    '';
    modifiers = {
      description = "Create a directory and set CWD";
    };
  };
}
```

**Declared in:** [nixos/modules/programs/fish.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/fish.nix)

## `programs.fish.shellFunctions.<name>.body`

The function body. You may provide a path or a string containing the fish function body.

**Type:** `string`

**Declared in:** [nixos/modules/programs/fish.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/fish.nix)

## `programs.fish.shellFunctions.<name>.modifiers`

Modifiers to be applied to the function. This is a string, concatenated with a space after the function nane

**Type:** `attribute set of anything`

**Default:**

```nix
"input for 'lib.cli.toCommandLine'"
```

**Declared in:** [nixos/modules/programs/fish.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/fish.nix)

## `programs.fish.shellInit`

Shell script code called during fish shell initialisation.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/programs/fish.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/fish.nix)

## `programs.fish.useBabelfish`

If enabled, the configured environment will be translated to native fish using [babelfish](https://github.com/bouk/babelfish). Otherwise, [foreign-env](https://github.com/oh-my-fish/plugin-foreign-env) will be used.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/programs/fish.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/fish.nix)

## `programs.fish.vendor.completions.enable`

Whether fish should use completion files provided by other packages.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/programs/fish.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/fish.nix)

## `programs.fish.vendor.config.enable`

Whether fish should source configuration snippets provided by other packages.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/programs/fish.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/fish.nix)

## `programs.fish.vendor.functions.enable`

Whether fish should autoload fish functions provided by other packages.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/programs/fish.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/fish.nix)
