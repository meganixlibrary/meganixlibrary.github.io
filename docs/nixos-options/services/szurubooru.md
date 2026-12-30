---
title: "services.szurubooru"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.szurubooru"
license: "MIT"
options: 28
---

# services.szurubooru

## `services.szurubooru.enable`

Whether to enable Szurubooru, an image board engine dedicated for small and medium communities.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/szurubooru.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/szurubooru.nix)

## `services.szurubooru.client.package`

The client package to use.

**Type:** `package`

**Default:**

```nix
pkgs.szurubooru.client
```

**Declared in:** [nixos/modules/services/web-apps/szurubooru.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/szurubooru.nix)

## `services.szurubooru.dataDir`

The path to the data directory in which Szurubooru will store its data.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/szurubooru"
```

**Example:**

```nix
"/var/lib/szuru"
```

**Declared in:** [nixos/modules/services/web-apps/szurubooru.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/szurubooru.nix)

## `services.szurubooru.database.host`

Host on which the PostgreSQL database runs.

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Example:**

```nix
"192.168.1.2"
```

**Declared in:** [nixos/modules/services/web-apps/szurubooru.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/szurubooru.nix)

## `services.szurubooru.database.name`

Name of the PostgreSQL database.

**Type:** `string`

**Default:**

```nix
szurubooru.database.name
```

**Example:**

```nix
"szuru"
```

**Declared in:** [nixos/modules/services/web-apps/szurubooru.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/szurubooru.nix)

## `services.szurubooru.database.passwordFile`

A file containing the password for the PostgreSQL user.

**Type:** `absolute path`

**Example:**

```nix
"/run/secrets/szurubooru-db-password"
```

**Declared in:** [nixos/modules/services/web-apps/szurubooru.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/szurubooru.nix)

## `services.szurubooru.database.port`

The port under which PostgreSQL listens to.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
5432
```

**Declared in:** [nixos/modules/services/web-apps/szurubooru.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/szurubooru.nix)

## `services.szurubooru.database.user`

PostgreSQL user.

**Type:** `string`

**Default:**

```nix
"szurubooru"
```

**Example:**

```nix
"szuru"
```

**Declared in:** [nixos/modules/services/web-apps/szurubooru.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/szurubooru.nix)

## `services.szurubooru.group`

Group under which Szurubooru runs.

**Type:** `string`

**Default:**

```nix
"szurubooru"
```

**Declared in:** [nixos/modules/services/web-apps/szurubooru.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/szurubooru.nix)

## `services.szurubooru.openFirewall`

Whether to open the firewall for the port in [`services.szurubooru.server.port`](#servicesszurubooruserverport).

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/szurubooru.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/szurubooru.nix)

## `services.szurubooru.server.package`

The server package to use.

**Type:** `package`

**Default:**

```nix
pkgs.szurubooru.server
```

**Declared in:** [nixos/modules/services/web-apps/szurubooru.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/szurubooru.nix)

## `services.szurubooru.server.host`

The host address for Szurubooru to bind to.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Example:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/web-apps/szurubooru.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/szurubooru.nix)

## `services.szurubooru.server.port`

Port to expose HTTP service.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8080
```

**Example:**

```nix
9000
```

**Declared in:** [nixos/modules/services/web-apps/szurubooru.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/szurubooru.nix)

## `services.szurubooru.server.settings`

Configuration to write to `config.yaml`. See <https://github.com/rr-/szurubooru/blob/master/server/config.yaml.dist> for more information.

**Type:** `open submodule of (YAML 1.1 value)`

**Declared in:** [nixos/modules/services/web-apps/szurubooru.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/szurubooru.nix)

## `services.szurubooru.server.settings.data_dir`

Path to the static files.

**Type:** `absolute path`

**Default:**

```nix
"${services.szurubooru.dataDir}/data"
```

**Example:**

```nix
"/srv/szurubooru/data"
```

**Declared in:** [nixos/modules/services/web-apps/szurubooru.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/szurubooru.nix)

## `services.szurubooru.server.settings.data_url`

Full URL to the data endpoint.

**Type:** `string`

**Default:**

```nix
"${services.szurubooru.server.settings.domain}/data/"
```

**Example:**

```nix
"http://example.com/content/"
```

**Declared in:** [nixos/modules/services/web-apps/szurubooru.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/szurubooru.nix)

## `services.szurubooru.server.settings.debug`

Whether to generate server logs.

**Type:** `signed integer`

**Default:**

```nix
0
```

**Example:**

```nix
1
```

**Declared in:** [nixos/modules/services/web-apps/szurubooru.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/szurubooru.nix)

## `services.szurubooru.server.settings.delete_source_files`

Whether to delete thumbnails and source files on post delete.

**Type:** `one of "yes", "no"`

**Default:**

```nix
"no"
```

**Example:**

```nix
"yes"
```

**Declared in:** [nixos/modules/services/web-apps/szurubooru.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/szurubooru.nix)

## `services.szurubooru.server.settings.domain`

Full URL to the homepage of this szurubooru site (with no trailing slash).

**Type:** `string`

**Example:**

```nix
"http://example.com"
```

**Declared in:** [nixos/modules/services/web-apps/szurubooru.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/szurubooru.nix)

## `services.szurubooru.server.settings.name`

Name shown in the website title and on the front page.

**Type:** `string`

**Default:**

```nix
"szurubooru"
```

**Example:**

```nix
"Szuru"
```

**Declared in:** [nixos/modules/services/web-apps/szurubooru.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/szurubooru.nix)

## `services.szurubooru.server.settings.secretFile`

File containing a secret used to salt the users' password hashes and generate filenames for static content.

**Type:** `absolute path`

**Example:**

```nix
"/run/secrets/szurubooru-server-secret"
```

**Declared in:** [nixos/modules/services/web-apps/szurubooru.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/szurubooru.nix)

## `services.szurubooru.server.settings.show_sql`

Whether to show SQL in server logs.

**Type:** `signed integer`

**Default:**

```nix
0
```

**Example:**

```nix
1
```

**Declared in:** [nixos/modules/services/web-apps/szurubooru.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/szurubooru.nix)

## `services.szurubooru.server.settings.smtp.host`

Host of the SMTP server used to send reset password.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/web-apps/szurubooru.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/szurubooru.nix)

## `services.szurubooru.server.settings.smtp.passFile`

File containing the password associated to the given user for the SMTP server.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/szurubooru-smtp-pass"
```

**Declared in:** [nixos/modules/services/web-apps/szurubooru.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/szurubooru.nix)

## `services.szurubooru.server.settings.smtp.port`

Port of the SMTP server.

**Type:** `null or 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
null
```

**Example:**

```nix
25
```

**Declared in:** [nixos/modules/services/web-apps/szurubooru.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/szurubooru.nix)

## `services.szurubooru.server.settings.smtp.user`

User to connect to the SMTP server.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"bot"
```

**Declared in:** [nixos/modules/services/web-apps/szurubooru.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/szurubooru.nix)

## `services.szurubooru.server.threads`

Number of waitress threads to start.

**Type:** `signed integer`

**Default:**

```nix
4
```

**Example:**

```nix
6
```

**Declared in:** [nixos/modules/services/web-apps/szurubooru.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/szurubooru.nix)

## `services.szurubooru.user`

User account under which Szurubooru runs.

**Type:** `string`

**Default:**

```nix
"szurubooru"
```

**Declared in:** [nixos/modules/services/web-apps/szurubooru.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/szurubooru.nix)
