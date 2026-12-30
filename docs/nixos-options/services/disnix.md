---
title: "services.disnix"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.disnix"
license: "MIT"
options: 6
---

# services.disnix

## `services.disnix.enable`

Whether to enable Disnix.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/disnix.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/disnix.nix)

## `services.disnix.enableMultiUser`

Whether to support multi-user mode by enabling the Disnix D-Bus service

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/disnix.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/disnix.nix)

## `services.disnix.enableProfilePath`

Whether to enable exposing the Disnix profiles in the system's PATH.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/disnix.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/disnix.nix)

## `services.disnix.package`

The disnix package to use.

**Type:** `package`

**Default:**

```nix
pkgs.disnix
```

**Declared in:** [nixos/modules/services/misc/disnix.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/disnix.nix)

## `services.disnix.profiles`

Names of the Disnix profiles to expose in the system's PATH

**Type:** `list of string`

**Default:**

```nix
[
  "default"
]
```

**Declared in:** [nixos/modules/services/misc/disnix.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/disnix.nix)

## `services.disnix.useWebServiceInterface`

Whether to enable the DisnixWebService interface running on Apache Tomcat.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/disnix.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/disnix.nix)
