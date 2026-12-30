---
title: "services.tinyauth"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.tinyauth"
license: "MIT"
options: 16
---

# services.tinyauth

## `services.tinyauth.enable`

Whether to enable Tinyauth server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/tinyauth.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tinyauth.nix)

## `services.tinyauth.enableUnixSocket`

Whether to enable a UNIX domain socket at `/run/tinyauth/tinyauth.sock` instead of listening on an IP address and port..

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/tinyauth.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tinyauth.nix)

## `services.tinyauth.package`

The tinyauth package to use.

**Type:** `package`

**Default:**

```nix
pkgs.tinyauth
```

**Declared in:** [nixos/modules/services/security/tinyauth.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tinyauth.nix)

## `services.tinyauth.dataDir`

The directory where Tinyauth will store its data.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/tinyauth"
```

**Declared in:** [nixos/modules/services/security/tinyauth.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tinyauth.nix)

## `services.tinyauth.environmentFile`

Path to an environment file loaded for Tinyauth.

This can be used to securely store tokens and secrets outside of the world-readable Nix store.

Example contents of the file:

```
TINYAUTH_AUTH_USERS=user-hash
TINYAUTH_OAUTH_PROVIDERS_GOOGLE_CLIENTSECRET=client-secret
```

**Type:** `absolute path`

**Default:**

```nix
"/dev/null"
```

**Example:**

```nix
"/var/lib/secrets/tinyauth"
```

**Declared in:** [nixos/modules/services/security/tinyauth.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tinyauth.nix)

## `services.tinyauth.group`

Group account under which Tinyauth runs.

**Type:** `string`

**Default:**

```nix
"tinyauth"
```

**Declared in:** [nixos/modules/services/security/tinyauth.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tinyauth.nix)

## `services.tinyauth.settings`

Environment variables that will be passed to Tinyauth. The "TINYAUTH\_" prefix will be prepended to the setting names. See [configuration options](https://tinyauth.app/docs/reference/configuration) for supported values.

**Type:** `open submodule of attribute set of (atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/security/tinyauth.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tinyauth.nix)

## `services.tinyauth.settings.ANALYTICS_ENABLED`

Whether to enable anonymous version collection.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/security/tinyauth.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tinyauth.nix)

## `services.tinyauth.settings.APPURL`

URL of the app.

**Type:** `string`

**Example:**

```nix
"https://auth.example.com"
```

**Declared in:** [nixos/modules/services/security/tinyauth.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tinyauth.nix)

## `services.tinyauth.settings.AUTH_LOGINMAXRETRIES`

Maximum login attempts before timeout (0 to disable).

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
3
```

**Declared in:** [nixos/modules/services/security/tinyauth.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tinyauth.nix)

## `services.tinyauth.settings.AUTH_LOGINTIMEOUT`

Login timeout in seconds after max retries reached (0 to disable).

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
300
```

**Declared in:** [nixos/modules/services/security/tinyauth.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tinyauth.nix)

## `services.tinyauth.settings.AUTH_TRUSTEDPROXIES`

Comma-separated list of trusted proxy addresses.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/security/tinyauth.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tinyauth.nix)

## `services.tinyauth.settings.RESOURCES_ENABLED`

Whether to enable the resources server.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/tinyauth.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tinyauth.nix)

## `services.tinyauth.settings.SERVER_ADDRESS`

Address to bind the server to.

**Type:** `string`

**Default:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/security/tinyauth.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tinyauth.nix)

## `services.tinyauth.settings.SERVER_PORT`

The port to run the server on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
3000
```

**Declared in:** [nixos/modules/services/security/tinyauth.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tinyauth.nix)

## `services.tinyauth.user`

User account under which Tinyauth runs.

**Type:** `string`

**Default:**

```nix
"tinyauth"
```

**Declared in:** [nixos/modules/services/security/tinyauth.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/tinyauth.nix)
