---
title: "services.nebula-lighthouse-service"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.nebula-lighthouse-service"
license: "MIT"
options: 3
---

# services.nebula-lighthouse-service

## `services.nebula-lighthouse-service.enable`

Whether to enable nebula-lighthouse-service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/nebula-lighthouse-service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nebula-lighthouse-service.nix)

## `services.nebula-lighthouse-service.settings`

Configuration for nebula-lighthouse-service.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  max-port = 65535;
  min-port = 49152;
  "webserver.ip" = "127.0.0.1";
  "webserver.port" = 8080;
}
```

**Declared in:** [nixos/modules/services/networking/nebula-lighthouse-service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nebula-lighthouse-service.nix)

## `services.nebula-lighthouse-service.user`

The user and group to run nebula-lighthouse-service as.

**Type:** `string`

**Default:**

```nix
"nebula-lighthouse"
```

**Example:**

```nix
"nebula-lighthouse"
```

**Declared in:** [nixos/modules/services/networking/nebula-lighthouse-service.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nebula-lighthouse-service.nix)
