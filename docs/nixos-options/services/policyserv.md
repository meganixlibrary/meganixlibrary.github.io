---
title: "services.policyserv"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.policyserv"
license: "MIT"
options: 11
---

# services.policyserv

## `services.policyserv.enable`

Whether to enable an MSC4294 Policy Server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/matrix/policyserv.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/policyserv.nix)

## `services.policyserv.package`

The policyserv package to use.

**Type:** `package`

**Default:**

```nix
pkgs.policyserv
```

**Declared in:** [nixos/modules/services/matrix/policyserv.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/policyserv.nix)

## `services.policyserv.environmentFiles`

Environment files that can be used to pass secrets.

**Type:** `list of path not in the Nix store`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "/run/keys/policyserv.env"
]
```

**Declared in:** [nixos/modules/services/matrix/policyserv.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/policyserv.nix)

## `services.policyserv.postgres.createLocally`

Whether to enable and set up PostgreSQL locally.

This will automatically created a `policyserv` database and a local user, that can authenticate over UNIX domain sockets with `SO_PEERCRED`.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/matrix/policyserv.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/policyserv.nix)

## `services.policyserv.settings`

Environment variables that configure policyserv.

Check the [documentation](https://github.com/matrix-org/policyserv/blob/main/README.md#deploying) for all possible variables.

Use the `environmentFiles` option to pass secrets.

**Type:** `open submodule of attribute set of string`

**Declared in:** [nixos/modules/services/matrix/policyserv.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/policyserv.nix)

## `services.policyserv.settings.PS_DATABASE`

URI for the PostgreSQL database.

**Type:** `string`

**Default:**

```nix
"postgresql://policyserv@/policyserv?host=/var/run/postgresql"
```

**Declared in:** [nixos/modules/services/matrix/policyserv.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/policyserv.nix)

## `services.policyserv.settings.PS_DATABASE_MIGRATIONS_DIR`

Path to the database migration files.

**Type:** `absolute path`

**Default:**

```nix
${config.services.policyserv.package}/share/policyserv/migrations
```

**Declared in:** [nixos/modules/services/matrix/policyserv.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/policyserv.nix)

## `services.policyserv.settings.PS_HOMESERVER_EVENT_SIGNING_KEY_PATH`

Path to the signing key to sign events.

Will be generated, if the path does not exist.

**Type:** `string`

**Default:**

```nix
"/var/lib/policyserv/event.key"
```

**Declared in:** [nixos/modules/services/matrix/policyserv.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/policyserv.nix)

## `services.policyserv.settings.PS_HOMESERVER_NAME`

Hostname of the policy server.

**Type:** `string`

**Example:**

```nix
"policyserv.example.org"
```

**Declared in:** [nixos/modules/services/matrix/policyserv.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/policyserv.nix)

## `services.policyserv.settings.PS_HOMESERVER_SIGNING_KEY_PATH`

Path to the homeserver signing key.

Will be generated, if the path does not exist.

**Type:** `string`

**Default:**

```nix
"/var/lib/policyserv/homeserver.key"
```

**Declared in:** [nixos/modules/services/matrix/policyserv.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/policyserv.nix)

## `services.policyserv.settings.PS_HTTP_BIND`

Host and port to bind the HTTP service to.

**Type:** `string`

**Default:**

```nix
"localhost:8080"
```

**Declared in:** [nixos/modules/services/matrix/policyserv.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/policyserv.nix)
