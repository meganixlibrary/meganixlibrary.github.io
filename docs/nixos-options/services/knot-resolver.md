---
title: "services.knot-resolver"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.knot-resolver"
license: "MIT"
options: 5
---

# services.knot-resolver

## `services.knot-resolver.enable`

Whether to enable knot-resolver (version 6) domain name server. DNSSEC validation is turned on by default. If you want to use knot-resolver 5, please use services.kresd.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/knot-resolver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/knot-resolver.nix)

## `services.knot-resolver.managerPackage`

The knot-resolver-manager_6 package to use.

**Type:** `package`

**Default:**

```nix
pkgs.knot-resolver-manager_6
```

**Example:**

```nix
pkgs.knot-resolver-manager_6.override { extraFeatures = true; }
```

**Declared in:** [nixos/modules/services/networking/knot-resolver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/knot-resolver.nix)

## `services.knot-resolver.settings`

Nix-based (RFC 42) configuration for Knot Resolver. For configuration reference (described as YAML) see <https://www.knot-resolver.cz/documentation/latest/config-overview.html>

**Type:** `open submodule of (YAML 1.1 value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/knot-resolver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/knot-resolver.nix)

## `services.knot-resolver.settings.network.listen`

List of interfaces to listen to and its configuration.

**Type:** `list of (open submodule of (YAML 1.1 value))`

**Default:**

```nix
[
  {
    interface = [ "127.0.0.1" ];
    kind = "dns";
    freebind = false;
  }
]
++ lib.optionals config.networking.enableIPv6 [
  {
    interface = [ "::1" ];
    kind = "dns";
    freebind = false;
  }
 ];
```

**Declared in:** [nixos/modules/services/networking/knot-resolver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/knot-resolver.nix)

## `services.knot-resolver.settings.workers`

The number of running kresd (Knot Resolver daemon) workers. If set to 'auto', it is equal to number of CPUs available.

**Type:** `value "auto" (singular enum) or (unsigned integer, meaning >=0)`

**Default:**

```nix
1
```

**Declared in:** [nixos/modules/services/networking/knot-resolver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/knot-resolver.nix)
