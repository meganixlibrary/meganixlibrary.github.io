---
title: "programs.npm"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.npm"
license: "MIT"
options: 3
---

# programs.npm

## `programs.npm.enable`

Whether to enable `npm` global config.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/npm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/npm.nix)

## `programs.npm.package`

The nodejs package to use.

**Type:** `package`

**Default:**

```nix
pkgs.nodejs
```

**Declared in:** [nixos/modules/programs/npm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/npm.nix)

## `programs.npm.npmrc`

The system-wide npm configuration. See <https://docs.npmjs.com/misc/config>.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
''
  prefix = ''${HOME}/.npm
''
```

**Example:**

```nix
''
  prefix = ''${HOME}/.npm
  https-proxy=proxy.example.com
  init-license=MIT
  init-author-url=https://www.npmjs.com/
  color=true
''
```

**Declared in:** [nixos/modules/programs/npm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/npm.nix)
