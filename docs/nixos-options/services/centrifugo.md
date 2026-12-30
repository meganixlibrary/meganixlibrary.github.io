---
title: "services.centrifugo"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.centrifugo"
license: "MIT"
options: 6
---

# services.centrifugo

## `services.centrifugo.enable`

Whether to enable Centrifugo messaging server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/centrifugo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/centrifugo.nix)

## `services.centrifugo.package`

The centrifugo package to use.

**Type:** `package`

**Default:**

```nix
pkgs.centrifugo
```

**Declared in:** [nixos/modules/services/networking/centrifugo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/centrifugo.nix)

## `services.centrifugo.credentials`

Environment variables with absolute paths to credentials files to load on service startup.

**Type:** `attribute set of absolute path`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  CENTRIFUGO_UNI_GRPC_TLS_KEY = "/run/keys/centrifugo-uni-grpc-tls.key";
}
```

**Declared in:** [nixos/modules/services/networking/centrifugo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/centrifugo.nix)

## `services.centrifugo.environmentFiles`

Files to load environment variables from. Options set via environment variables take precedence over `settings`.

See the [Centrifugo documentation](https://centrifugal.dev/docs/server/configuration#os-environment-variables) for the environment variable name format.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/centrifugo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/centrifugo.nix)

## `services.centrifugo.extraGroups`

Additional groups for the systemd service.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "redis-centrifugo"
]
```

**Declared in:** [nixos/modules/services/networking/centrifugo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/centrifugo.nix)

## `services.centrifugo.settings`

Declarative Centrifugo configuration. See the [Centrifugo documentation](https://centrifugal.dev/docs/server/configuration) for a list of options.

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/centrifugo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/centrifugo.nix)
