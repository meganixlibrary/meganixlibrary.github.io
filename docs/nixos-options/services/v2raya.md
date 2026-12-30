---
title: "services.v2raya"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.v2raya"
license: "MIT"
options: 3
---

# services.v2raya

## `services.v2raya.enable`

Whether to enable the v2rayA service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/v2raya.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/v2raya.nix)

## `services.v2raya.package`

The v2raya package to use.

**Type:** `package`

**Default:**

```nix
pkgs.v2raya
```

**Declared in:** [nixos/modules/services/networking/v2raya.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/v2raya.nix)

## `services.v2raya.cliPackage`

The v2ray package to use. This is the package used for overriding the value of the `v2ray` attribute in the package set by `services.v2raya.package`.

**Type:** `package`

**Default:**

```nix
pkgs.v2ray
```

**Example:**

```nix
pkgs.xray
```

**Declared in:** [nixos/modules/services/networking/v2raya.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/v2raya.nix)
