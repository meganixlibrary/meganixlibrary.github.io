---
title: "services.lemmy"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.lemmy"
license: "MIT"
options: 17
---

# services.lemmy

## `services.lemmy.enable`

Whether to enable Lemmy, a federated alternative to Reddit.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/lemmy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lemmy.nix)

## `services.lemmy.adminPasswordFile`

File which contains the value of `setup.admin_password`.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/lemmy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lemmy.nix)

## `services.lemmy.caddy.enable`

Whether to enable exposing Lemmy with the Caddy reverse proxy.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/lemmy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lemmy.nix)

## `services.lemmy.database.createLocally`

Whether to enable creation of a local PostgreSQL database.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/lemmy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lemmy.nix)

## `services.lemmy.database.uri`

The connection URI to use. Takes priority over the configuration file if set.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"postgres:///lemmy?host=/run/postgresql&user=lemmy"
```

**Declared in:** [nixos/modules/services/web-apps/lemmy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lemmy.nix)

## `services.lemmy.database.uriFile`

File which contains the database uri.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/lemmy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lemmy.nix)

## `services.lemmy.nginx.enable`

Whether to enable exposing Lemmy with the nginx reverse proxy.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/lemmy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lemmy.nix)

## `services.lemmy.pictrsApiKeyFile`

File which contains the value of `pictrs.api_key`.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/lemmy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lemmy.nix)

## `services.lemmy.server.package`

The lemmy-server package to use.

**Type:** `package`

**Default:**

```nix
pkgs.lemmy-server
```

**Declared in:** [nixos/modules/services/web-apps/lemmy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lemmy.nix)

## `services.lemmy.settings`

Lemmy configuration

**Type:** `open submodule of (JSON value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/lemmy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lemmy.nix)

## `services.lemmy.settings.captcha.enabled`

Whether to enable captcha.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/lemmy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lemmy.nix)

## `services.lemmy.settings.captcha.difficulty`

Difficulty of the captcha to solve.

**Type:** `one of "easy", "medium", "hard"`

**Default:**

```nix
"medium"
```

**Declared in:** [nixos/modules/services/web-apps/lemmy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lemmy.nix)

## `services.lemmy.settings.hostname`

Public domain name of the instance.

**Type:** `string`

**Example:**

```nix
"lemmy.ml"
```

**Declared in:** [nixos/modules/services/web-apps/lemmy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lemmy.nix)

## `services.lemmy.settings.port`

Port where Lemmy should listen for incoming requests.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8536
```

**Declared in:** [nixos/modules/services/web-apps/lemmy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lemmy.nix)

## `services.lemmy.smtpPasswordFile`

File which contains the value of `email.smtp_password`.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/lemmy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lemmy.nix)

## `services.lemmy.ui.package`

The lemmy-ui package to use.

**Type:** `package`

**Default:**

```nix
pkgs.lemmy-ui
```

**Declared in:** [nixos/modules/services/web-apps/lemmy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lemmy.nix)

## `services.lemmy.ui.port`

Port where lemmy-ui should listen for incoming requests.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
1234
```

**Declared in:** [nixos/modules/services/web-apps/lemmy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lemmy.nix)
