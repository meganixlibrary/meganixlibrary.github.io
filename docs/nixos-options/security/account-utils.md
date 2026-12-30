---
title: "security.account-utils"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=security.account-utils"
license: "MIT"
options: 4
---

# security.account-utils

## `security.account-utils.enable`

Whether to enable the account-utils implementation of Unix user authentication and management.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/security/account-utils.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/account-utils.nix)

## `security.account-utils.package`

The account-utils package to use.

**Type:** `package`

**Default:**

```nix
pkgs.account-utils
```

**Declared in:** [nixos/modules/security/account-utils.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/account-utils.nix)

## `security.account-utils.extraArgs`

List of arguments to pass to the socket activated service executables.

> **Note:** This is passed to both pwupdd and pwaccessd, which support identical flags.

**Type:** `list of non-empty string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--debug"
  "-v"
]
```

**Declared in:** [nixos/modules/security/account-utils.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/account-utils.nix)

## `security.account-utils.pwaccessd.settings`

Options for pwaccessd. See `pwaccessd.conf(5)` for available options.

**Type:** `open submodule of attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/security/account-utils.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/account-utils.nix)
