---
title: "services.jitterentropy-rngd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.jitterentropy-rngd"
license: "MIT"
options: 7
---

# services.jitterentropy-rngd

## `services.jitterentropy-rngd.enable`

Whether to enable jitterentropy-rngd service configuration.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/jitterentropy-rngd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/jitterentropy-rngd.nix)

## `services.jitterentropy-rngd.package`

The jitterentropy-rngd package to use.

**Type:** `package`

**Default:**

```nix
pkgs.jitterentropy-rngd
```

**Declared in:** [nixos/modules/services/security/jitterentropy-rngd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/jitterentropy-rngd.nix)

## `services.jitterentropy-rngd.flags`

Additional flags to pass to jitterentropy

**Type:** `signed integer`

**Default:**

```nix
0
```

**Declared in:** [nixos/modules/services/security/jitterentropy-rngd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/jitterentropy-rngd.nix)

## `services.jitterentropy-rngd.forceSP800-90B`

Force SP800-90B mode for entropy reading

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/security/jitterentropy-rngd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/jitterentropy-rngd.nix)

## `services.jitterentropy-rngd.memlockLimit`

Set limit for lockable memory with mlock

**Type:** `string`

**Default:**

```nix
"2M"
```

**Declared in:** [nixos/modules/services/security/jitterentropy-rngd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/jitterentropy-rngd.nix)

## `services.jitterentropy-rngd.osr`

Oversampling rate for jitterentropy (3 to 20)

**Type:** `integer between 3 and 20 (both inclusive)`

**Default:**

```nix
3
```

**Declared in:** [nixos/modules/services/security/jitterentropy-rngd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/jitterentropy-rngd.nix)

## `services.jitterentropy-rngd.verbose`

Enable verbose log messages

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/security/jitterentropy-rngd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/jitterentropy-rngd.nix)
