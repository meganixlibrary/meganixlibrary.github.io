---
title: "services.corteza"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.corteza"
license: "MIT"
options: 9
---

# services.corteza

## `services.corteza.enable`

Whether to enable Corteza, a low-code platform.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/development/corteza.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/corteza.nix)

## `services.corteza.package`

The corteza package to use.

**Type:** `package`

**Default:**

```nix
pkgs.corteza
```

**Declared in:** [nixos/modules/services/development/corteza.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/corteza.nix)

## `services.corteza.address`

IP for the HTTP server.

**Type:** `string`

**Default:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/development/corteza.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/corteza.nix)

## `services.corteza.group`

The group to run Corteza under.

**Type:** `string`

**Default:**

```nix
"corteza"
```

**Declared in:** [nixos/modules/services/development/corteza.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/corteza.nix)

## `services.corteza.openFirewall`

Whether to open ports in the firewall.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/development/corteza.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/corteza.nix)

## `services.corteza.port`

Port for the HTTP server.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
80
```

**Declared in:** [nixos/modules/services/development/corteza.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/corteza.nix)

## `services.corteza.settings`

Configuration for Corteza, will be passed as environment variables. See <https://docs.cortezaproject.org/corteza-docs/2026.9/devops-guide/references/configuration/server.html>.

**Type:** `open submodule of attribute set of string`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/development/corteza.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/corteza.nix)

## `services.corteza.settings.HTTP_WEBAPP_ENABLED`

Whether to enable webapps.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/development/corteza.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/corteza.nix)

## `services.corteza.user`

The user to run Corteza under.

**Type:** `string`

**Default:**

```nix
"corteza"
```

**Declared in:** [nixos/modules/services/development/corteza.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/corteza.nix)
