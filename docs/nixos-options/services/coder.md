---
title: "services.coder"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.coder"
license: "MIT"
options: 18
---

# services.coder

## `services.coder.enable`

Whether to enable Coder service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/coder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/coder.nix)

## `services.coder.package`

The coder package to use.

**Type:** `package`

**Default:**

```nix
pkgs.coder
```

**Declared in:** [nixos/modules/services/web-apps/coder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/coder.nix)

## `services.coder.accessUrl`

Access URL should be a external IP address or domain with DNS records pointing to Coder.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"https://coder.example.com"
```

**Declared in:** [nixos/modules/services/web-apps/coder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/coder.nix)

## `services.coder.database.createLocally`

Create the database and database user locally.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/coder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/coder.nix)

## `services.coder.database.database`

Name of database.

**Type:** `string`

**Default:**

```nix
"coder"
```

**Declared in:** [nixos/modules/services/web-apps/coder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/coder.nix)

## `services.coder.database.host`

Hostname hosting the database.

**Type:** `string`

**Default:**

```nix
"/run/postgresql"
```

**Declared in:** [nixos/modules/services/web-apps/coder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/coder.nix)

## `services.coder.database.password`

Password for accessing the database.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/coder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/coder.nix)

## `services.coder.database.sslmode`

Password for accessing the database.

**Type:** `null or string`

**Default:**

```nix
"disable"
```

**Declared in:** [nixos/modules/services/web-apps/coder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/coder.nix)

## `services.coder.database.username`

Username for accessing the database.

**Type:** `string`

**Default:**

```nix
"coder"
```

**Declared in:** [nixos/modules/services/web-apps/coder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/coder.nix)

## `services.coder.environment.extra`

Extra environment variables to pass run Coder's server with. See [Coder configuration reference](https://coder.com/docs/@main/admin/setup/configuration-reference).

**Type:** `attribute set`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  CODER_OAUTH2_GITHUB_ALLOWED_ORGS = "your-org";
  CODER_OAUTH2_GITHUB_ALLOW_SIGNUPS = true;
}
```

**Declared in:** [nixos/modules/services/web-apps/coder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/coder.nix)

## `services.coder.environment.file`

Systemd environment file to add to Coder. See [Coder configuration reference](https://coder.com/docs/@main/admin/setup/configuration-reference).

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/coder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/coder.nix)

## `services.coder.group`

Group under which the coder service runs.

> **Note:** If left as the default value this group will automatically be created on system activation, otherwise it needs to be configured manually.

**Type:** `string`

**Default:**

```nix
"coder"
```

**Declared in:** [nixos/modules/services/web-apps/coder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/coder.nix)

## `services.coder.homeDir`

Home directory for coder user.

**Type:** `string`

**Default:**

```nix
"/var/lib/coder"
```

**Declared in:** [nixos/modules/services/web-apps/coder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/coder.nix)

## `services.coder.listenAddress`

Listen address.

**Type:** `string`

**Default:**

```nix
"127.0.0.1:3000"
```

**Declared in:** [nixos/modules/services/web-apps/coder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/coder.nix)

## `services.coder.tlsCert`

The path to the TLS certificate.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/coder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/coder.nix)

## `services.coder.tlsKey`

The path to the TLS key.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/coder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/coder.nix)

## `services.coder.user`

User under which the coder service runs.

> **Note:** If left as the default value this user will automatically be created on system activation, otherwise it needs to be configured manually.

**Type:** `string`

**Default:**

```nix
"coder"
```

**Declared in:** [nixos/modules/services/web-apps/coder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/coder.nix)

## `services.coder.wildcardAccessUrl`

If you are providing TLS certificates directly to the Coder server, you must use a single certificate for the root and wildcard domains.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"*.coder.example.com"
```

**Declared in:** [nixos/modules/services/web-apps/coder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/coder.nix)
