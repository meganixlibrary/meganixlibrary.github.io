---
title: "services.rosec"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.rosec"
license: "MIT"
options: 4
---

# services.rosec

## `services.rosec.enable`

Whether to enable rosec, a secrets daemon implementing the freedesktop.org Secret Service API.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/rosec.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/rosec.nix)

## `services.rosec.package`

The rosec package to use.

**Type:** `package`

**Default:**

```nix
pkgs.rosec
```

**Declared in:** [nixos/modules/services/security/rosec.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/rosec.nix)

## `services.rosec.pam.enable`

Whether to enable PAM integration to automatically unlock the rosec vault on login.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/rosec.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/rosec.nix)

## `services.rosec.pam.services`

List of PAM services for which to enable rosec automatic unlock.

**Type:** `list of string`

**Default:**

```nix
[
  "login"
]
```

**Example:**

```nix
[
  "login"
  "greetd"
]
```

**Declared in:** [nixos/modules/services/security/rosec.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/rosec.nix)
