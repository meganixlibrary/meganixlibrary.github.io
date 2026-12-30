---
title: "services.writefreely"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.writefreely"
license: "MIT"
options: 24
---

# services.writefreely

## `services.writefreely.enable`

Whether to enable Writefreely, build a digital writing community.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/writefreely.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/writefreely.nix)

## `services.writefreely.package`

The writefreely package to use.

**Type:** `package`

**Default:**

```nix
pkgs.writefreely
```

**Declared in:** [nixos/modules/services/web-apps/writefreely.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/writefreely.nix)

## `services.writefreely.acme.enable`

Whether or not to automatically fetch and configure SSL certs.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/writefreely.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/writefreely.nix)

## `services.writefreely.admin.initialPasswordFile`

Path to a file containing the initial password for the admin user. If not provided, a random password will be generated and stored at `/var/lib/writefreely/initial-admin-pw`.

**Type:** `null or path not in the Nix store`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/writefreely.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/writefreely.nix)

## `services.writefreely.admin.name`

The name of the first admin user.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/writefreely.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/writefreely.nix)

## `services.writefreely.database.createLocally`

When [`services.writefreely.database.type`](#serviceswritefreelydatabasetype) is set to `"mysql"`, this option will enable the MySQL service locally.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/writefreely.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/writefreely.nix)

## `services.writefreely.database.host`

The database host to connect to.

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/web-apps/writefreely.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/writefreely.nix)

## `services.writefreely.database.migrate`

Whether or not to automatically run migrations on startup.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/writefreely.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/writefreely.nix)

## `services.writefreely.database.name`

The name of the database to store data in.

**Type:** `string`

**Default:**

```nix
"writefreely"
```

**Declared in:** [nixos/modules/services/web-apps/writefreely.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/writefreely.nix)

## `services.writefreely.database.passwordFile`

The file to load the database password from.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/writefreely.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/writefreely.nix)

## `services.writefreely.database.port`

The port used when connecting to the database host.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
3306
```

**Declared in:** [nixos/modules/services/web-apps/writefreely.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/writefreely.nix)

## `services.writefreely.database.tls`

Whether or not TLS should be used for the database connection.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/writefreely.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/writefreely.nix)

## `services.writefreely.database.type`

The database provider to use.

**Type:** `one of "sqlite3", "mysql"`

**Default:**

```nix
"sqlite3"
```

**Declared in:** [nixos/modules/services/web-apps/writefreely.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/writefreely.nix)

## `services.writefreely.database.user`

The database user to connect as.

**Type:** `null or string`

**Default:**

```nix
"writefreely"
```

**Declared in:** [nixos/modules/services/web-apps/writefreely.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/writefreely.nix)

## `services.writefreely.email.smtpPasswordFile`

The file to load the password for the smtp email server.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/writefreely.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/writefreely.nix)

## `services.writefreely.group`

Group under which Writefreely is ran.

**Type:** `string`

**Default:**

```nix
"writefreely"
```

**Declared in:** [nixos/modules/services/web-apps/writefreely.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/writefreely.nix)

## `services.writefreely.host`

The public host name to serve.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"example.com"
```

**Declared in:** [nixos/modules/services/web-apps/writefreely.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/writefreely.nix)

## `services.writefreely.nginx.enable`

Whether or not to enable and configure nginx as a proxy for WriteFreely.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/writefreely.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/writefreely.nix)

## `services.writefreely.nginx.forceSSL`

Whether or not to force the use of SSL.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/writefreely.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/writefreely.nix)

## `services.writefreely.settings`

Writefreely configuration (`config.ini`). Refer to <https://writefreely.org/docs/latest/admin/config> for details.

**Type:** `open submodule of attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/writefreely.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/writefreely.nix)

## `services.writefreely.settings.app.theme`

The theme to apply.

**Type:** `string`

**Default:**

```nix
"write"
```

**Declared in:** [nixos/modules/services/web-apps/writefreely.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/writefreely.nix)

## `services.writefreely.settings.server.port`

The port WriteFreely should listen on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
"80"
```

**Declared in:** [nixos/modules/services/web-apps/writefreely.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/writefreely.nix)

## `services.writefreely.stateDir`

The state directory where keys and data are stored.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/writefreely"
```

**Declared in:** [nixos/modules/services/web-apps/writefreely.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/writefreely.nix)

## `services.writefreely.user`

User under which Writefreely is ran.

**Type:** `string`

**Default:**

```nix
"writefreely"
```

**Declared in:** [nixos/modules/services/web-apps/writefreely.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/writefreely.nix)
