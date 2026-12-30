---
title: "services.pocket-id"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.pocket-id"
license: "MIT"
options: 11
---

# services.pocket-id

## `services.pocket-id.enable`

Whether to enable Pocket ID server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/pocket-id.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/pocket-id.nix)

## `services.pocket-id.package`

The pocket-id package to use.

**Type:** `package`

**Default:**

```nix
pkgs.pocket-id
```

**Declared in:** [nixos/modules/services/security/pocket-id.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/pocket-id.nix)

## `services.pocket-id.credentials`

Credentials which are loaded from the contents of the specified file paths.

This can be used to securely store tokens and secrets outside of the world-readable Nix store.

See [PocketID environment variables](https://pocket-id.org/docs/configuration/environment-variables) (all with the `_FILE` suffix).

Accepts an attrset mapping from the variable name *without its `_FILE` suffix* to the path on disk.

Alternatively you can use `services.pocket-id.environmentFile` to define all the variables in a single file.

**Type:** `attribute set of absolute path`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  ENCRYPTION_KEY = "/run/secrets/pocket-id/encryption-key";
}
```

**Declared in:** [nixos/modules/services/security/pocket-id.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/pocket-id.nix)

## `services.pocket-id.dataDir`

The directory where Pocket ID will store its data, such as the database when using SQLite.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/pocket-id"
```

**Declared in:** [nixos/modules/services/security/pocket-id.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/pocket-id.nix)

## `services.pocket-id.environmentFile`

Path to an environment file to be loaded. This can be used to securely store tokens and secrets outside of the world-readable Nix store.

See [PocketID environment variables](https://pocket-id.org/docs/configuration/environment-variables).

Example contents of the file: MAXMIND_LICENSE_KEY=your-license-key

Alternatively you can use `services.pocket-id.credentials` to define each variable in separate files.

**Type:** `absolute path`

**Default:**

```nix
"/dev/null"
```

**Example:**

```nix
"/var/lib/secrets/pocket-id"
```

**Declared in:** [nixos/modules/services/security/pocket-id.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/pocket-id.nix)

## `services.pocket-id.group`

Group account under which Pocket ID runs.

**Type:** `string`

**Default:**

```nix
"pocket-id"
```

**Declared in:** [nixos/modules/services/security/pocket-id.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/pocket-id.nix)

## `services.pocket-id.settings`

Environment variables to be passed.

See [PocketID environment variables](https://pocket-id.org/docs/configuration/environment-variables).

**Type:** `open submodule of attribute set of (atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/security/pocket-id.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/pocket-id.nix)

## `services.pocket-id.settings.ANALYTICS_DISABLED`

Whether to disable analytics.

See the [analytics documentation](https://pocket-id.org/docs/configuration/analytics/).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/security/pocket-id.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/pocket-id.nix)

## `services.pocket-id.settings.APP_URL`

The URL where you will access the app.

**Type:** `string`

**Default:**

```nix
"http://localhost"
```

**Declared in:** [nixos/modules/services/security/pocket-id.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/pocket-id.nix)

## `services.pocket-id.settings.TRUST_PROXY`

Whether the app is behind a reverse proxy.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/security/pocket-id.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/pocket-id.nix)

## `services.pocket-id.user`

User account under which Pocket ID runs.

**Type:** `string`

**Default:**

```nix
"pocket-id"
```

**Declared in:** [nixos/modules/services/security/pocket-id.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/pocket-id.nix)
