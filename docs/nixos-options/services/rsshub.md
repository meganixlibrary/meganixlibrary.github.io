---
title: "services.rsshub"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.rsshub"
license: "MIT"
options: 12
---

# services.rsshub

## `services.rsshub.enable`

Whether to enable RSSHub service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/rsshub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/rsshub.nix)

## `services.rsshub.package`

The rsshub package to use.

**Type:** `package`

**Default:**

```nix
pkgs.rsshub
```

**Declared in:** [nixos/modules/services/web-apps/rsshub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/rsshub.nix)

## `services.rsshub.openFirewall`

Whether to open the firewall for the specified port.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/rsshub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/rsshub.nix)

## `services.rsshub.redis.enable`

Whether to enable Redis for RSSHub.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/rsshub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/rsshub.nix)

## `services.rsshub.redis.createLocally`

Create and use a local Redis instance. Sets `services.redis.servers.rsshub`.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/rsshub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/rsshub.nix)

## `services.rsshub.redis.host`

The Redis host.

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/web-apps/rsshub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/rsshub.nix)

## `services.rsshub.redis.port`

The Redis port.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
6379
```

**Declared in:** [nixos/modules/services/web-apps/rsshub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/rsshub.nix)

## `services.rsshub.secretFiles`

Environment variables stored in files for secrets. See <https://docs.rsshub.app/deploy/config> for available options.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ config.sops.secrets.rsshub.path ]
```

**Declared in:** [nixos/modules/services/web-apps/rsshub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/rsshub.nix)

## `services.rsshub.settings`

Environment variables for RSSHub. See <https://docs.rsshub.app/deploy/config> for available options.

**Type:** `open submodule of attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  REQUEST_TIMEOUT = "3000";
  REQUEST_RETRY = "10";
  CHROMIUM_EXECUTABLE_PATH = lib.getExe pkgs.chromium;
}
```

**Declared in:** [nixos/modules/services/web-apps/rsshub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/rsshub.nix)

## `services.rsshub.settings.LISTEN_INADDR_ANY`

Listen to any address

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/rsshub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/rsshub.nix)

## `services.rsshub.settings.NO_LOGFILES`

Print logs into stderr.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/rsshub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/rsshub.nix)

## `services.rsshub.settings.PORT`

Listen on port.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
1200
```

**Declared in:** [nixos/modules/services/web-apps/rsshub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/rsshub.nix)
