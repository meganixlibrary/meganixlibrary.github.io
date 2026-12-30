---
title: "services.part-db"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.part-db"
license: "MIT"
options: 10
---

# services.part-db

## `services.part-db.enable`

Whether to enable PartDB.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/part-db.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/part-db.nix)

## `services.part-db.enableNginx`

Whether to enable nginx or not. If enabled, an nginx virtual host will be created for access to part-db. If not enabled, then you may use `${config.services.part-db.package}/public` as your document root in whichever webserver you wish to setup.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/part-db.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/part-db.nix)

## `services.part-db.enablePostgresql`

Whether to configure the postgresql database for part-db. If enabled, a database and user will be created for part-db.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/part-db.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/part-db.nix)

## `services.part-db.package`

The part-db package to use.

**Type:** `package`

**Default:**

```nix
pkgs.part-db
```

**Declared in:** [nixos/modules/services/web-apps/part-db.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/part-db.nix)

## `services.part-db.environmentFile`

Path to a file containing extra Part-DB environment variables in dotenv format. This can be used for secrets such as `APP_SECRET` without putting them in the Nix store.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/part-db.env"
```

**Declared in:** [nixos/modules/services/web-apps/part-db.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/part-db.nix)

## `services.part-db.phpPackage`

The php package to use.

**Type:** `package`

**Default:**

```nix
pkgs.php
```

**Declared in:** [nixos/modules/services/web-apps/part-db.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/part-db.nix)

## `services.part-db.poolConfig`

Options for the PartDB PHP pool. See the documentation on \<literal>php-fpm.conf\</literal> for details on configuration directives.

**Type:** `attribute set of (string or signed integer or boolean)`

**Default:**

```nix
''
  {
    "pm" = "dynamic";
    "pm.max_children" = 32;
    "pm.start_servers" = 2;
    "pm.min_spare_servers" = 2;
    "pm.max_spare_servers" = 4;
    "pm.max_requests" = 500;
  }
''
```

**Declared in:** [nixos/modules/services/web-apps/part-db.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/part-db.nix)

## `services.part-db.settings`

Options for part-db configuration. Refer to <https://github.com/Part-DB/Part-DB-server/blob/master/.env> for details on supported values. All \<option>\_FILE values supported by upstream are supported here.

**Type:** `open submodule of attribute set of (string or signed integer or boolean)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  DATABASE_URL = "postgresql://db_user@localhost/db_name?serverVersion=16.6&charset=utf8&host=/var/run/postgresql";
}
```

**Declared in:** [nixos/modules/services/web-apps/part-db.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/part-db.nix)

## `services.part-db.settings.DATABASE_URL`

The postgresql database server to connect to. Defauls to local postgresql unix socket

**Type:** `string`

**Default:**

```nix
"postgresql://part-db@localhost/part-db?serverVersion=\${config.services.postgresql.package.version}&host=/run/postgresql"
```

**Declared in:** [nixos/modules/services/web-apps/part-db.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/part-db.nix)

## `services.part-db.virtualHost`

The virtualHost at which you wish part-db to be served.

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/web-apps/part-db.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/part-db.nix)
