---
title: "services.inventree"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.inventree"
license: "MIT"
options: 16
---

# services.inventree

## `services.inventree.enable`

Whether to enable inventree.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/inventree.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/inventree.nix)

## `services.inventree.package`

Which package to use for the InvenTree instance.

**Type:** `package`

**Default:**

```nix
pkgs.inventree
```

**Declared in:** [nixos/modules/services/misc/inventree.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/inventree.nix)

## `services.inventree.adminPasswordFile`

Path to a file containing admin password

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/keys/inventree-password"
```

**Declared in:** [nixos/modules/services/misc/inventree.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/inventree.nix)

## `services.inventree.dataDir`

Inventree's data storage path. Will be `/var/lib/inventree` by default.

**Type:** `string`

**Default:**

```nix
"/var/lib/inventree"
```

**Declared in:** [nixos/modules/services/misc/inventree.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/inventree.nix)

## `services.inventree.database.createLocally`

Create the database and database user locally.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/inventree.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/inventree.nix)

## `services.inventree.database.dbhost`

Database host or socket path.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/misc/inventree.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/inventree.nix)

## `services.inventree.database.dbname`

Database name.

**Type:** `string`

**Default:**

```nix
"inventree"
```

**Declared in:** [nixos/modules/services/misc/inventree.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/inventree.nix)

## `services.inventree.database.dbport`

Database host port.

**Type:** `null or 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
null
```

**Example:**

```nix
5432
```

**Declared in:** [nixos/modules/services/misc/inventree.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/inventree.nix)

## `services.inventree.database.dbtype`

Database type.

**Type:** `null or one of "postgresql", "mysql"`

**Default:**

```nix
"postgresql"
```

**Declared in:** [nixos/modules/services/misc/inventree.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/inventree.nix)

## `services.inventree.database.dbuser`

Database username.

**Type:** `string`

**Default:**

```nix
"inventree"
```

**Declared in:** [nixos/modules/services/misc/inventree.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/inventree.nix)

## `services.inventree.database.passwordFile`

A file containing the password corresponding to \<option>database.dbuser\</option>.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/keys/inventree-dbpassword"
```

**Declared in:** [nixos/modules/services/misc/inventree.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/inventree.nix)

## `services.inventree.domain`

The INVENTREE_SITE_URL option defines the base URL for the InvenTree server. This is a critical setting, and it is required for correct operation of the server. If not specified, the server will attempt to determine the site URL automatically - but this may not always be correct!

The site URL is the URL that users will use to access the InvenTree server. For example, if the server is accessible at `https://inventree.example.com`, the site URL should be set to `https://inventree.example.com`. Note that this is not necessarily the same as the internal URL that the server is running on - the internal URL will depend entirely on your server configuration and may be obscured by a reverse proxy or other such setup.

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Example:**

```nix
"inventree.example.com"
```

**Declared in:** [nixos/modules/services/misc/inventree.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/inventree.nix)

## `services.inventree.group`

Group under which InvenTree runs.

**Type:** `string`

**Default:**

```nix
"inventree"
```

**Declared in:** [nixos/modules/services/misc/inventree.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/inventree.nix)

## `services.inventree.secretKeyFile`

Path to a file containing the secret key

**Type:** `absolute path`

**Default:**

```nix
"${cfg.dataDir}/secret_key.txt"
```

**Example:**

```nix
"/run/keys/inventree-secret-key"
```

**Declared in:** [nixos/modules/services/misc/inventree.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/inventree.nix)

## `services.inventree.settings`

InvenTree config options.

See [the documentation](https://docs.inventree.org/en/stable/start/config/) for available options.

**Type:** `attribute set of (null or absolute path or string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  INVENTREE_CACHE_ENABLED = true;
  INVENTREE_CACHE_HOST = "localhost";
  INVENTREE_EMAIL_HOST = "smtp.example.com";
  INVENTREE_EMAIL_PORT = 25;
}
```

**Declared in:** [nixos/modules/services/misc/inventree.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/inventree.nix)

## `services.inventree.user`

User under which InvenTree runs.

**Type:** `string`

**Default:**

```nix
"inventree"
```

**Declared in:** [nixos/modules/services/misc/inventree.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/inventree.nix)
