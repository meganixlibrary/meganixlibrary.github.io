---
title: "programs.git"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.git"
license: "MIT"
options: 8
---

# programs.git

## `programs.git.enable`

Whether to enable git, a distributed version control system.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/git.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/git.nix)

## `programs.git.package`

The git package to use.

**Type:** `package`

**Default:**

```nix
pkgs.git
```

**Example:**

```nix
gitFull
```

**Declared in:** [nixos/modules/programs/git.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/git.nix)

## `programs.git.attributes`

Assign git attributes to files (one pattern per line):

```
PATTERN1 ATTR1 ATTR2 ...
```

Blank lines and lines beginning with # are ignored. See `gitattributes(5)` for more information.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
"*.pdf diff=pdf"
```

**Declared in:** [nixos/modules/programs/git.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/git.nix)

## `programs.git.config`

Configuration to write to /etc/gitconfig. A list can also be specified to keep the configuration in order. For example, setting `config` to `[ { foo.x = 42; } { bar.y = 42; }]` will put the `foo` section before the `bar` section unlike the default alphabetical order, which can be helpful for sections such as `include` and `includeIf`. See the CONFIGURATION FILE section of `git-config(1)` for more information.

**Type:** `(attribute set of attribute set of anything) or list of attribute set of attribute set of anything`

**Default:**

```nix
[ ]
```

**Example:**

```nix
{
  init = {
    defaultBranch = "main";
  };
  url = {
    "https://github.com/" = {
      insteadOf = [
        "gh:"
        "github:"
      ];
    };
  };
}
```

**Declared in:** [nixos/modules/programs/git.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/git.nix)

## `programs.git.lfs.enable`

Whether to enable git-lfs (Large File Storage).

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/git.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/git.nix)

## `programs.git.lfs.enablePureSSHTransfer`

Whether to enable Enable pure SSH transfer in server side by adding git-lfs-transfer to environment.systemPackages.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/git.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/git.nix)

## `programs.git.lfs.package`

The git-lfs package to use.

**Type:** `package`

**Default:**

```nix
pkgs.git-lfs
```

**Declared in:** [nixos/modules/programs/git.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/git.nix)

## `programs.git.prompt.enable`

Whether to enable automatically sourcing git-prompt.sh. This does not change \$PS1; it simply provides relevant utility functions.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/git.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/git.nix)
