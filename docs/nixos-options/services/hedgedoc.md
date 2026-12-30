---
title: "services.hedgedoc"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.hedgedoc"
license: "MIT"
options: 16
---

# services.hedgedoc

## `services.hedgedoc.enable`

Whether to enable the HedgeDoc Markdown Editor.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/hedgedoc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/hedgedoc.nix)

## `services.hedgedoc.package`

The hedgedoc package to use.

**Type:** `package`

**Default:**

```nix
pkgs.hedgedoc
```

**Declared in:** [nixos/modules/services/web-apps/hedgedoc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/hedgedoc.nix)

## `services.hedgedoc.configureNginx`

Whether to configure nginx as a reverse proxy.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/hedgedoc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/hedgedoc.nix)

## `services.hedgedoc.environmentFile`

Environment file as defined in [`systemd.exec(5)`](https://www.freedesktop.org/software/systemd/man/systemd.exec.html).

Secrets may be passed to the service without adding them to the world-readable Nix store, by specifying placeholder variables as the option value in Nix and setting these variables accordingly in the environment file.

Snippet of HedgeDoc config containing a secret:

```
services.hedgedoc.settings.dbURL = "postgres://hedgedoc:\${DB_PASSWORD}@db-host:5432/hedgedocdb";
```

and the content of this environment file:

````
  DB_PASSWORD=verysecretdbpassword
```
````

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/var/lib/hedgedoc/hedgedoc.env"
```

**Declared in:** [nixos/modules/services/web-apps/hedgedoc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/hedgedoc.nix)

## `services.hedgedoc.settings`

HedgeDoc configuration, see <https://docs.hedgedoc.org/configuration/> for documentation.

**Type:** `open submodule of (JSON value)`

**Declared in:** [nixos/modules/services/web-apps/hedgedoc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/hedgedoc.nix)

## `services.hedgedoc.settings.allowGravatar`

Whether to enable [Libravatar](https://wiki.libravatar.org/) as profile picture source on your instance.

Despite the naming of the setting, Hedgedoc replaced Gravatar with Libravatar in [CodiMD 1.4.0](https://hedgedoc.org/releases/1.4.0/)

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/hedgedoc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/hedgedoc.nix)

## `services.hedgedoc.settings.allowOrigin`

List of domains to whitelist.

**Type:** `list of string`

**Default:**

```nix
with config.services.hedgedoc.settings; [ host ] ++ lib.optionals (domain != null) [ domain ]
```

**Example:**

```nix
[
  "localhost"
  "hedgedoc.org"
]
```

**Declared in:** [nixos/modules/services/web-apps/hedgedoc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/hedgedoc.nix)

## `services.hedgedoc.settings.db`

Specify the configuration for sequelize. HedgeDoc supports `mysql`, `postgres`, `sqlite` and `mssql`. See <https://sequelize.readthedocs.io/en/v3/> for more information.

> **Note:** The relevant parts will be overridden if you set `dbURL`.

> **Note:** The `sqlite` backend only supports paths under `/var/lib/hedgedoc`.

**Type:** `attribute set`

**Default:**

```nix
{
  dialect = "sqlite";
  storage = "/var/lib/hedgedoc/db.sqlite";
}
```

**Example:**

```nix
db = {
  username = "hedgedoc";
  database = "hedgedoc";
  host = "localhost:5432";
  # or via socket
  # host = "/run/postgresql";
  dialect = "postgresql";
};
```

**Declared in:** [nixos/modules/services/web-apps/hedgedoc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/hedgedoc.nix)

## `services.hedgedoc.settings.domain`

Domain to use for website.

This is useful if you are trying to run hedgedoc behind a reverse proxy.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"hedgedoc.org"
```

**Declared in:** [nixos/modules/services/web-apps/hedgedoc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/hedgedoc.nix)

## `services.hedgedoc.settings.host`

Address to listen on.

**Type:** `null or string`

**Default:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/web-apps/hedgedoc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/hedgedoc.nix)

## `services.hedgedoc.settings.path`

Path to UNIX domain socket to listen on

> **Note:** If specified, `host` and `port` will be ignored.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/hedgedoc/hedgedoc.sock"
```

**Declared in:** [nixos/modules/services/web-apps/hedgedoc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/hedgedoc.nix)

## `services.hedgedoc.settings.port`

Port to listen on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
3000
```

**Example:**

```nix
80
```

**Declared in:** [nixos/modules/services/web-apps/hedgedoc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/hedgedoc.nix)

## `services.hedgedoc.settings.protocolUseSSL`

Use `https://` for all links.

This is useful if you are trying to run hedgedoc behind a reverse proxy.

> **Note:** Only applied if `domain` is set.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/hedgedoc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/hedgedoc.nix)

## `services.hedgedoc.settings.uploadsPath`

Directory for storing uploaded images.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/hedgedoc/uploads"
```

**Declared in:** [nixos/modules/services/web-apps/hedgedoc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/hedgedoc.nix)

## `services.hedgedoc.settings.urlPath`

URL path for the website.

This is useful if you are hosting hedgedoc on a path like `www.example.com/hedgedoc`

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"hedgedoc"
```

**Declared in:** [nixos/modules/services/web-apps/hedgedoc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/hedgedoc.nix)

## `services.hedgedoc.settings.useSSL`

Enable to use SSL server.

> **Note:** This will also enable `protocolUseSSL`.
>
> It will also require you to set the following:
>
> - `sslKeyPath`
> - `sslCertPath`
> - `sslCAPath`
> - `dhParamPath`

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/hedgedoc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/hedgedoc.nix)
