---
title: "services.drasl"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.drasl"
license: "MIT"
options: 6
---

# services.drasl

## `services.drasl.enable`

Whether to enable Drasl.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/drasl.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/drasl.nix)

## `services.drasl.enableDebug`

Whether to enable debugging.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/drasl.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/drasl.nix)

## `services.drasl.package`

The drasl package to use.

**Type:** `package`

**Default:**

```nix
pkgs.drasl
```

**Declared in:** [nixos/modules/services/web-apps/drasl.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/drasl.nix)

## `services.drasl.settings`

Configuration for Drasl. See the [Drasl documentation](https://github.com/unmojang/drasl/blob/master/doc/configuration.md) for possible options.

**Type:** `open submodule of (TOML value)`

**Declared in:** [nixos/modules/services/web-apps/drasl.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/drasl.nix)

## `services.drasl.settings.RegistrationOIDC`

List of OpenID connect providers.

**Type:** `list of (open submodule of (TOML value))`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/web-apps/drasl.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/drasl.nix)

## `services.drasl.settings.RegistrationOIDC.*.ClientSecretFile`

Path to a file containing the OIDC client secret.

> **Note:** The NixOS module will automatically load this file using systemd's LoadCredential. Make sure this file is only readable by the root user.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/drasl.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/drasl.nix)
