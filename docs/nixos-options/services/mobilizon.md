---
title: "services.mobilizon"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.mobilizon"
license: "MIT"
options: 15
---

# services.mobilizon

## `services.mobilizon.enable`

Whether to enable Mobilizon federated organization and mobilization platform.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/mobilizon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mobilizon.nix)

## `services.mobilizon.package`

The mobilizon package to use.

**Type:** `package`

**Default:**

```nix
pkgs.mobilizon
```

**Declared in:** [nixos/modules/services/web-apps/mobilizon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mobilizon.nix)

## `services.mobilizon.nginx.enable`

Whether an Nginx virtual host should be set up to serve Mobilizon.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/mobilizon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mobilizon.nix)

## `services.mobilizon.settings`

Mobilizon Elixir documentation, see <https://docs.joinmobilizon.org/administration/configure/reference/> for supported values.

**Type:** `open submodule of attribute set of attribute set of (Elixir value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/mobilizon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mobilizon.nix)

## `services.mobilizon.settings.":mobilizon".":instance".email_from`

The email for the From: header in emails

**Type:** `string or (raw elixir)`

**Default:**

```nix
noreply@${settings.":mobilizon".":instance".hostname}
```

**Declared in:** [nixos/modules/services/web-apps/mobilizon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mobilizon.nix)

## `services.mobilizon.settings.":mobilizon".":instance".email_reply_to`

The email for the Reply-To: header in emails

**Type:** `string or (raw elixir)`

**Default:**

```nix
${email_from}
```

**Declared in:** [nixos/modules/services/web-apps/mobilizon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mobilizon.nix)

## `services.mobilizon.settings.":mobilizon".":instance".hostname`

Your instance's hostname

**Type:** `string or (raw elixir)`

**Declared in:** [nixos/modules/services/web-apps/mobilizon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mobilizon.nix)

## `services.mobilizon.settings.":mobilizon".":instance".name`

The fallback instance name if not configured into the admin UI

**Type:** `string or (raw elixir)`

**Declared in:** [nixos/modules/services/web-apps/mobilizon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mobilizon.nix)

## `services.mobilizon.settings.":mobilizon"."Mobilizon.Storage.Repo".database`

Name of the database

**Type:** `null or string or (raw elixir)`

**Default:**

```nix
"mobilizon_prod"
```

**Declared in:** [nixos/modules/services/web-apps/mobilizon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mobilizon.nix)

## `services.mobilizon.settings.":mobilizon"."Mobilizon.Storage.Repo".socket_dir`

Path to the postgres socket directory.

Set this to null if you want to connect to a remote database.

If non-null, the local PostgreSQL server will be configured with the configured database, permissions, and required extensions.

If connecting to a remote database, please follow the instructions on how to setup your database: <https://docs.joinmobilizon.org/administration/install/release/#database-setup>

**Type:** `null or string or (raw elixir)`

**Default:**

```nix
"/run/postgresql"
```

**Declared in:** [nixos/modules/services/web-apps/mobilizon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mobilizon.nix)

## `services.mobilizon.settings.":mobilizon"."Mobilizon.Storage.Repo".username`

User used to connect to the database

**Type:** `null or string or (raw elixir)`

**Default:**

```nix
"mobilizon"
```

**Declared in:** [nixos/modules/services/web-apps/mobilizon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mobilizon.nix)

## `services.mobilizon.settings.":mobilizon"."Mobilizon.Web.Endpoint".has_reverse_proxy`

Whether you use a reverse proxy

**Type:** `boolean or (raw elixir)`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/mobilizon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mobilizon.nix)

## `services.mobilizon.settings.":mobilizon"."Mobilizon.Web.Endpoint".http.ip`

The IP address to listen on. Defaults to \[::1\] notated as a byte tuple.

**Type:** `(elixir tuple) or (raw elixir)`

**Default:**

```nix
{
  _elixirType = "tuple";
  value = [
    0
    0
    0
    0
    0
    0
    0
    1
  ];
}
```

**Declared in:** [nixos/modules/services/web-apps/mobilizon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mobilizon.nix)

## `services.mobilizon.settings.":mobilizon"."Mobilizon.Web.Endpoint".http.port`

The port to run the server

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive) or (raw elixir)`

**Default:**

```nix
4000
```

**Declared in:** [nixos/modules/services/web-apps/mobilizon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mobilizon.nix)

## `services.mobilizon.settings.":mobilizon"."Mobilizon.Web.Endpoint".url.host`

Your instance's hostname for generating URLs throughout the app

**Type:** `string or (raw elixir)`

**Default:**

\${settings.":mobilizon".":instance".hostname}

**Declared in:** [nixos/modules/services/web-apps/mobilizon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mobilizon.nix)
