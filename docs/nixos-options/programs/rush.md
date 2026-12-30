---
title: "programs.rush"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.rush"
license: "MIT"
options: 6
---

# programs.rush

## `programs.rush.enable`

Whether to enable Restricted User Shell..

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/rush.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/rush.nix)

## `programs.rush.package`

The rush package to use.

**Type:** `package`

**Default:**

```nix
pkgs.rush
```

**Declared in:** [nixos/modules/programs/rush.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/rush.nix)

## `programs.rush.global`

The `global` statement defines global settings.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/programs/rush.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/rush.nix)

## `programs.rush.rules`

The rule statement configures a GNU Rush rule. This is a block statement, which means that all statements located between it and the next rule statement (or end of file, whichever occurs first) modify the definition of that rule.

**Type:** `attribute set of strings concatenated with "\n"`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/programs/rush.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/rush.nix)

## `programs.rush.shell`

The resolved shell path that users can inherit to set `rush` as their login shell. This is a convenience option for use in user definitions. Example: `users.users.alice = { inherit (config.programs.rush) shell; ... };`

**Type:** `package or absolute path` (read only)

**Declared in:** [nixos/modules/programs/rush.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/rush.nix)

## `programs.rush.wrap`

Whether to wrap the `rush` binary with a SUID-enabled wrapper. This is required if [`security.enableWrappers`](../security.md#securityenablewrappers) is enabled in your configuration.

**Type:** `boolean`

**Default:**

```nix
config.security.enableWrappers
```

**Declared in:** [nixos/modules/programs/rush.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/rush.nix)
