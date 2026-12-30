---
title: "programs.lazygit"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.lazygit"
license: "MIT"
options: 3
---

# programs.lazygit

## `programs.lazygit.enable`

Whether to enable lazygit, a simple terminal UI for git commands.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/lazygit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/lazygit.nix)

## `programs.lazygit.package`

The lazygit package to use.

**Type:** `package`

**Default:**

```nix
pkgs.lazygit
```

**Declared in:** [nixos/modules/programs/lazygit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/lazygit.nix)

## `programs.lazygit.settings`

Lazygit configuration.

See <https://github.com/jesseduffield/lazygit/blob/master/docs/Config.md> for documentation.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/programs/lazygit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/lazygit.nix)
