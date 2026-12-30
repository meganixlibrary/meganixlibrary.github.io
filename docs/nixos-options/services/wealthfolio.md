---
title: "services.wealthfolio"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.wealthfolio"
license: "MIT"
options: 14
---

# services.wealthfolio

## `services.wealthfolio.enable`

Whether to enable Wealthfolio personal investment tracker.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/wealthfolio.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wealthfolio.nix)

## `services.wealthfolio.package`

The wealthfolio-server package to use.

**Type:** `package`

**Default:**

```nix
pkgs.wealthfolio-server
```

**Declared in:** [nixos/modules/services/web-apps/wealthfolio.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wealthfolio.nix)

## `services.wealthfolio.address`

The IP address the Wealthfolio server binds to.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/web-apps/wealthfolio.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wealthfolio.nix)

## `services.wealthfolio.authPasswordHashFile`

Path to a file containing the Argon2id PHC string defining the login password. Required for web access unless `authRequired` is false.

Generate with: `printf 'your-password' | argon2 yoursalt16chars! -id -e`

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
config.age.secrets.wealthfolio-hash.path
```

**Declared in:** [nixos/modules/services/web-apps/wealthfolio.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wealthfolio.nix)

## `services.wealthfolio.authRequired`

Whether to require internal authentication.

Security Note: The server panics at startup if the listener is bound to a non-loopback address and authentication is disabled. Set this to `false` only if a reverse proxy handles authentication for you.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/wealthfolio.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wealthfolio.nix)

## `services.wealthfolio.authTokenTtlMinutes`

JWT access token lifetime in minutes. (e.g., 1440 for 24h, 10080 for 7d).

**Type:** `positive integer, meaning >0`

**Default:**

```nix
60
```

**Declared in:** [nixos/modules/services/web-apps/wealthfolio.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wealthfolio.nix)

## `services.wealthfolio.cookieSecure`

Controls the Secure attribute on the authentication session cookie.

- auto: Sets Secure based on HTTPS protocol.
- true: Always sets Secure (Use behind a reverse proxy that terminates HTTPS).
- false: Never sets Secure (Not recommended).

**Type:** `one of "auto", "true", "false"`

**Default:**

```nix
"auto"
```

**Declared in:** [nixos/modules/services/web-apps/wealthfolio.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wealthfolio.nix)

## `services.wealthfolio.corsAllowOrigins`

Comma-separated list of allowed CORS origins.

Security Note: The server panics at startup if `*` is used while authentication is enabled, as this is a CSRF vector. Set explicit origins matching your deployment URL (scheme + host + port).

**Type:** `string`

**Default:**

```nix
"*"
```

**Example:**

```nix
"https://wealthfolio.example.com"
```

**Declared in:** [nixos/modules/services/web-apps/wealthfolio.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wealthfolio.nix)

## `services.wealthfolio.logFormat`

Log output format. `json` is recommended if shipping to log aggregators.

**Type:** `one of "text", "json"`

**Default:**

```nix
"text"
```

**Declared in:** [nixos/modules/services/web-apps/wealthfolio.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wealthfolio.nix)

## `services.wealthfolio.openFirewall`

Whether to automatically open the specified port in the system firewall.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/wealthfolio.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wealthfolio.nix)

## `services.wealthfolio.port`

The port the Wealthfolio server listens on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8088
```

**Declared in:** [nixos/modules/services/web-apps/wealthfolio.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wealthfolio.nix)

## `services.wealthfolio.requestTimeoutMs`

HTTP request timeout in milliseconds. Default (5m) accommodates large broker syncs.

**Type:** `positive integer, meaning >0`

**Default:**

```nix
300000
```

**Declared in:** [nixos/modules/services/web-apps/wealthfolio.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wealthfolio.nix)

## `services.wealthfolio.requireDatabaseEncryption`

Enforces database encryption.

WARNING: This does not encrypt an existing database. If you have an existing plaintext database, you must keep this `false`, stop the service, and manually run `wealthfolio-server db encrypt` against your data directory before enabling.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/wealthfolio.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wealthfolio.nix)

## `services.wealthfolio.secretKeyFile`

Path to a file containing the 32-byte secret key used for encrypting sensitive data at rest (broker credentials, API keys) and signing JWT tokens.

Generate with: `openssl rand -base64 32`.

Note: Losing this key means losing access to all stored encrypted secrets. There is no recovery.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
config.age.secrets.wealthfolio-key.path
```

**Declared in:** [nixos/modules/services/web-apps/wealthfolio.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/wealthfolio.nix)
