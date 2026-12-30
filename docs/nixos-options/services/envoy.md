---
title: "services.envoy"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.envoy"
license: "MIT"
options: 4
---

# services.envoy

## `services.envoy.enable`

Whether to enable Envoy reverse proxy.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/envoy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/envoy.nix)

## `services.envoy.package`

The envoy package to use.

**Type:** `package`

**Default:**

```nix
pkgs.envoy
```

**Declared in:** [nixos/modules/services/networking/envoy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/envoy.nix)

## `services.envoy.requireValidConfig`

Whether a failure during config validation at build time is fatal. When the config can't be checked during build time, for example when it includes other files, disable this option.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/envoy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/envoy.nix)

## `services.envoy.settings`

Specify the configuration for Envoy in Nix.

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  admin = {
    access_log_path = "/dev/null";
    address = {
      socket_address = {
        protocol = "TCP";
        address = "127.0.0.1";
        port_value = 9901;
      };
    };
  };
  static_resources = {
    listeners = [];
    clusters = [];
  };
}
```

**Declared in:** [nixos/modules/services/networking/envoy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/envoy.nix)
