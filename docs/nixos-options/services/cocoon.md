---
title: "services.cocoon"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.cocoon"
license: "MIT"
options: 15
---

# services.cocoon

## `services.cocoon.enable`

Whether to enable cocoon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/cocoon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/cocoon.nix)

## `services.cocoon.package`

The cocoon package to use.

**Type:** `package`

**Default:**

```nix
pkgs.cocoon
```

**Declared in:** [nixos/modules/services/web-apps/cocoon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/cocoon.nix)

## `services.cocoon.environmentFiles`

File to load environment variables from. Loaded variables override values set in `environment`.

Use it to set values of `COCOON_ADMIN_PASSWORD` and `COCOON_SESSION_SECRE`.

Generate `COCOON_ADMIN_PASSWORD` with

```
openssl rand -hex 16
```

Generate `COCOON_SESSION_SECRET` with

```
openssl rand -hex 32
```

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/web-apps/cocoon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/cocoon.nix)

## `services.cocoon.settings`

Environment variables to set for the service. Secrets should be specified using `environmentFile`.

Refer to <https://github.com/haileyok/cocoon/blob/main/.env.example> and <https://github.com/haileyok/cocoon/blob/main/README.md> for available environment variables.

**Type:** `open submodule of attribute set of (null or string or absolute path)`

**Declared in:** [nixos/modules/services/web-apps/cocoon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/cocoon.nix)

## `services.cocoon.settings.COCOON_ADDR`

Address to bind the Cocoon instance to

**Type:** `string`

**Default:**

```nix
":8080"
```

**Example:**

```nix
":3000"
```

**Declared in:** [nixos/modules/services/web-apps/cocoon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/cocoon.nix)

## `services.cocoon.settings.COCOON_CONTACT_EMAIL`

Contact email for the Cocoon instance

**Type:** `string`

**Example:**

```nix
"me@example.com"
```

**Declared in:** [nixos/modules/services/web-apps/cocoon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/cocoon.nix)

## `services.cocoon.settings.COCOON_DATABASE_URL`

Database connection URL

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"postgres://cocoon:password@localhost:5432/cocoon?sslmode=disable"
```

**Declared in:** [nixos/modules/services/web-apps/cocoon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/cocoon.nix)

## `services.cocoon.settings.COCOON_DB_NAME`

Name of the SQLite database file (if using sqlite)

**Type:** `string`

**Default:**

```nix
"/var/lib/cocoon/cocoon.db"
```

**Declared in:** [nixos/modules/services/web-apps/cocoon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/cocoon.nix)

## `services.cocoon.settings.COCOON_DB_TYPE`

Type of database to use (sqlite or postgres)

**Type:** `string`

**Default:**

```nix
"sqlite"
```

**Declared in:** [nixos/modules/services/web-apps/cocoon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/cocoon.nix)

## `services.cocoon.settings.COCOON_DID`

DID web address for the Cocoon instance

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"did:web:cocoon.example.com"
```

**Declared in:** [nixos/modules/services/web-apps/cocoon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/cocoon.nix)

## `services.cocoon.settings.COCOON_HOSTNAME`

Hostname for the Cocoon instance

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"cocoon.example.com"
```

**Declared in:** [nixos/modules/services/web-apps/cocoon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/cocoon.nix)

## `services.cocoon.settings.COCOON_JWK_PATH`

Path to the JWK key file

Generate it with:

```
cocoon create-private-jwk --out /var/lib/cocoon/jwk.key
```

**Type:** `absolute path or string`

**Default:**

```nix
"/var/lib/cocoon/jwk.key"
```

**Declared in:** [nixos/modules/services/web-apps/cocoon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/cocoon.nix)

## `services.cocoon.settings.COCOON_RELAYS`

Comma-separated list of Nostr relays to connect to

**Type:** `string`

**Default:**

```nix
"https://bsky.network"
```

**Declared in:** [nixos/modules/services/web-apps/cocoon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/cocoon.nix)

## `services.cocoon.settings.COCOON_ROTATION_KEY_PATH`

Path to the rotation key file.

Generate it with:

```
cocoon create-rotation-key --out /var/lib/cocoon/rotation.key
```

**Type:** `absolute path or string`

**Default:**

```nix
"/var/lib/cocoon/rotation.key"
```

**Declared in:** [nixos/modules/services/web-apps/cocoon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/cocoon.nix)

## `services.cocoon.settings.COCOON_SESSION_COOKIE_KEY`

Name of the session cookie

**Type:** `string`

**Default:**

```nix
"session"
```

**Declared in:** [nixos/modules/services/web-apps/cocoon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/cocoon.nix)
