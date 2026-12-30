---
title: "security.run0"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=security.run0"
license: "MIT"
options: 7
---

# security.run0

## `security.run0.enable`

Whether to enable support for run0.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/security/run0.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/run0.nix)

## `security.run0.enableSudoAlias`

Alias of [`security.run0.sudo-shim.enable`](#securityrun0sudo-shimenable).

**Type:** `boolean`

**Declared in:** [nixos/modules/security/run0.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/run0.nix)

## `security.run0.persistentAuth.enable`

Whether to enable persistent authentication for sessions. Timeout configurable via [`security.polkit.settings.Polkitd.ExpirationSeconds`](polkit.md#securitypolkitsettingspolkitdexpirationseconds) .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/security/run0.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/run0.nix)

## `security.run0.persistentAuth.enableRemote`

Whether to enable persistent authentication for remote sessions.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/security/run0.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/run0.nix)

## `security.run0.sudo-shim.enable`

Whether to enable make `sudo` an alias to `run0`..

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/security/run0.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/run0.nix)

## `security.run0.sudo-shim.package`

The run0-sudo-shim package to use.

**Type:** `package`

**Default:**

```nix
pkgs.run0-sudo-shim
```

**Declared in:** [nixos/modules/security/run0.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/run0.nix)

## `security.run0.wheelNeedsPassword`

Whether users of the `wheel` group must provide a password to run commands as super user via `run0`.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/security/run0.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/run0.nix)
