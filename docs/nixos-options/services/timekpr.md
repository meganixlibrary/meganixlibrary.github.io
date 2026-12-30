---
title: "services.timekpr"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.timekpr"
license: "MIT"
options: 3
---

# services.timekpr

## `services.timekpr.enable`

Whether to enable Timekpr-nExT, a screen time managing application that helps optimizing time spent at computer for your subordinates, children or even for yourself.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/timekpr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/timekpr.nix)

## `services.timekpr.package`

The timekpr package to use.

**Type:** `package`

**Default:**

```nix
pkgs.timekpr
```

**Declared in:** [nixos/modules/services/security/timekpr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/timekpr.nix)

## `services.timekpr.adminUsers`

All listed users will become part of the `timekpr` group so they can manage timekpr settings without requiring sudo.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "alice"
  "bob"
]
```

**Declared in:** [nixos/modules/services/security/timekpr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/timekpr.nix)
