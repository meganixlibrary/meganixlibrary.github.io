---
title: "services.saslauthd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.saslauthd"
license: "MIT"
options: 4
---

# services.saslauthd

## `services.saslauthd.enable`

Whether to enable saslauthd, the Cyrus SASL authentication daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/system/saslauthd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/saslauthd.nix)

## `services.saslauthd.package`

The bin package to use.

**Type:** `package`

**Default:**

```nix
pkgs.cyrus_sasl.bin
```

**Declared in:** [nixos/modules/services/system/saslauthd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/saslauthd.nix)

## `services.saslauthd.config`

Configuration to use for Cyrus SASL authentication daemon.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/system/saslauthd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/saslauthd.nix)

## `services.saslauthd.mechanism`

Auth mechanism to use

**Type:** `string`

**Default:**

```nix
"pam"
```

**Declared in:** [nixos/modules/services/system/saslauthd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/saslauthd.nix)
