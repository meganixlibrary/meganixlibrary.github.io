---
title: "services.oncall"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.oncall"
license: "MIT"
options: 11
---

# services.oncall

## `services.oncall.enable`

Whether to enable Oncall web app.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/oncall.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/oncall.nix)

## `services.oncall.package`

The oncall package to use.

**Type:** `package`

**Default:**

```nix
pkgs.oncall
```

**Declared in:** [nixos/modules/services/web-apps/oncall.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/oncall.nix)

## `services.oncall.database.createLocally`

Whether to enable Create the database and database user locally..

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/oncall.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/oncall.nix)

## `services.oncall.secretFile`

A YAML file containing secrets such as database or user passwords. Some variables that can be considered secrets are:

- db.conn.kwargs.password: Password used to authenticate to the database.

- session.encrypt_key: Key for encrypting/signing session cookies. Change to random long values in production.

- session.sign_key: Key for encrypting/signing session cookies. Change to random long values in production.

**Type:** `absolute path not in the Nix store`

**Example:**

```nix
"/run/keys/oncall-dbpassword"
```

**Declared in:** [nixos/modules/services/web-apps/oncall.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/oncall.nix)

## `services.oncall.settings`

Extra configuration options to append or override. For available and default option values see [upstream configuration file](https://github.com/linkedin/oncall/blob/master/configs/config.yaml) and the administration part in the [offical documentation](https://oncall.tools/docs/admin_guide.html).

**Type:** `open submodule of (YAML 1.1 value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/oncall.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/oncall.nix)

## `services.oncall.settings.db.conn.kwargs.database`

Database name.

**Type:** `string`

**Default:**

```nix
"oncall"
```

**Declared in:** [nixos/modules/services/web-apps/oncall.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/oncall.nix)

## `services.oncall.settings.db.conn.kwargs.host`

Database host.

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/web-apps/oncall.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/oncall.nix)

## `services.oncall.settings.db.conn.kwargs.user`

Database user.

**Type:** `string`

**Default:**

```nix
"oncall"
```

**Declared in:** [nixos/modules/services/web-apps/oncall.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/oncall.nix)

## `services.oncall.settings.db.conn.require_auth`

Whether authentication is required to access the web app.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/oncall.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/oncall.nix)

## `services.oncall.settings.db.conn.str`

Database connection scheme. The default specifies the connection through a local socket.

**Type:** `string`

**Default:**

```nix
"%(scheme)s://%(user)s@%(host)s:%(port)s/%(database)s?charset=%(charset)s&unix_socket=/run/mysqld/mysqld.sock"
```

**Declared in:** [nixos/modules/services/web-apps/oncall.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/oncall.nix)

## `services.oncall.settings.oncall_host`

FQDN for the Oncall instance.

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/web-apps/oncall.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/oncall.nix)
