---
title: "services.kimai"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.kimai"
license: "MIT"
options: 15
---

# services.kimai

## `services.kimai.sites`

Specification of one or more Kimai sites to serve

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/kimai.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/kimai.nix)

## `services.kimai.sites.<name>.package`

The kimai package to use.

**Type:** `package`

**Default:**

```nix
pkgs.kimai
```

**Declared in:** [nixos/modules/services/web-apps/kimai.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/kimai.nix)

## `services.kimai.sites.<name>.database.charset`

Database charset.

**Type:** `string`

**Default:**

```nix
"utf8mb4"
```

**Declared in:** [nixos/modules/services/web-apps/kimai.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/kimai.nix)

## `services.kimai.sites.<name>.database.createLocally`

Create the database and database user locally.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/kimai.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/kimai.nix)

## `services.kimai.sites.<name>.database.host`

Database host address.

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/web-apps/kimai.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/kimai.nix)

## `services.kimai.sites.<name>.database.name`

Database name.

**Type:** `string`

**Default:**

```nix
"kimai"
```

**Declared in:** [nixos/modules/services/web-apps/kimai.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/kimai.nix)

## `services.kimai.sites.<name>.database.passwordFile`

A file containing the password corresponding to `database.user`.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/keys/kimai-dbpassword"
```

**Declared in:** [nixos/modules/services/web-apps/kimai.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/kimai.nix)

## `services.kimai.sites.<name>.database.port`

Database host port.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
3306
```

**Declared in:** [nixos/modules/services/web-apps/kimai.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/kimai.nix)

## `services.kimai.sites.<name>.database.serverVersion`

MySQL *exact* version string. Not used if `createdLocally` is set, but must be set otherwise. See <https://www.kimai.org/documentation/installation.html#column-table_name-in-where-clause-is-ambiguous> for how to set this value, especially if you're using MariaDB.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/kimai.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/kimai.nix)

## `services.kimai.sites.<name>.database.socket`

Path to the unix socket file to use for authentication.

**Type:** `null or absolute path`

**Default:**

```nix
/run/mysqld/mysqld.sock
```

**Declared in:** [nixos/modules/services/web-apps/kimai.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/kimai.nix)

## `services.kimai.sites.<name>.database.user`

Database user.

**Type:** `string`

**Default:**

```nix
"kimai"
```

**Declared in:** [nixos/modules/services/web-apps/kimai.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/kimai.nix)

## `services.kimai.sites.<name>.environmentFile`

Securely pass environment variabels to Kimai. This can be used to set other environement variables such as MAILER_URL.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/kimai.env"
```

**Declared in:** [nixos/modules/services/web-apps/kimai.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/kimai.nix)

## `services.kimai.sites.<name>.poolConfig`

Options for the Kimai PHP pool. See the documentation on `php-fpm.conf` for details on configuration directives.

**Type:** `attribute set of (string or signed integer or boolean)`

**Default:**

```nix
{
  pm = "dynamic";
  "pm.max_children" = 32;
  "pm.max_requests" = 500;
  "pm.max_spare_servers" = 4;
  "pm.min_spare_servers" = 2;
  "pm.start_servers" = 2;
}
```

**Declared in:** [nixos/modules/services/web-apps/kimai.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/kimai.nix)

## `services.kimai.sites.<name>.settings`

Structural Kimai's local.yaml configuration. Refer to <https://www.kimai.org/documentation/local-yaml.html#localyaml> for details.

**Type:** `attribute set of anything`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  kimai = {
    timesheet = {
      rounding = {
        default = {
          begin = 15;
          end = 15;
        };
      };
    };
  };
}
```

**Declared in:** [nixos/modules/services/web-apps/kimai.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/kimai.nix)

## `services.kimai.webserver`

The webserver to configure for the PHP frontend.

At the moment, only `nginx` is supported. PRs are welcome for support for other web servers.

**Type:** `value "nginx" (singular enum)`

**Default:**

```nix
"nginx"
```

**Declared in:** [nixos/modules/services/web-apps/kimai.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/kimai.nix)
