---
title: "services.tsidp"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.tsidp"
license: "MIT"
options: 12
---

# services.tsidp

## `services.tsidp.enable`

Whether to enable tsidp server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/tsidp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tsidp.nix)

## `services.tsidp.package`

The tsidp package to use.

**Type:** `package`

**Default:**

```nix
pkgs.tsidp
```

**Declared in:** [nixos/modules/services/security/tsidp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tsidp.nix)

## `services.tsidp.environmentFile`

Path to an environment file loaded for the tsidp service.

This can be used to securely store tokens and secrets outside of the world-readable Nix store.

Example contents of the file:

```
TS_AUTH_KEY=YOUR_TAILSCALE_AUTHKEY
```

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/tsidp"
```

**Declared in:** [nixos/modules/services/security/tsidp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tsidp.nix)

## `services.tsidp.settings.enableFunnel`

Use Tailscale Funnel to make tsidp available on the public internet so it works with SaaS products.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/security/tsidp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tsidp.nix)

## `services.tsidp.settings.enableSts`

Enable OAuth token exchange using RFC 8693.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/tsidp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tsidp.nix)

## `services.tsidp.settings.debugAllRequests`

For development. Prints all requests and responses.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/security/tsidp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tsidp.nix)

## `services.tsidp.settings.debugTsnet`

For development. Enables debug level logging with tsnet connection.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/security/tsidp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tsidp.nix)

## `services.tsidp.settings.hostName`

The hostname to use for the tsnet node.

**Type:** `string`

**Default:**

```nix
"idp"
```

**Declared in:** [nixos/modules/services/security/tsidp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tsidp.nix)

## `services.tsidp.settings.localPort`

Listen on localhost:\<port>.

**Type:** `null or 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/security/tsidp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tsidp.nix)

## `services.tsidp.settings.logLevel`

Set logging level: debug, info, warn, error.

**Type:** `one of "debug", "info", "warn", "error"`

**Default:**

```nix
"info"
```

**Declared in:** [nixos/modules/services/security/tsidp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tsidp.nix)

## `services.tsidp.settings.port`

Port to listen on (default: 443).

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
443
```

**Declared in:** [nixos/modules/services/security/tsidp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tsidp.nix)

## `services.tsidp.settings.useLocalTailscaled`

Use local tailscaled instead of tsnet.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/security/tsidp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tsidp.nix)
