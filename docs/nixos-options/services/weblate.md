---
title: "services.weblate"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.weblate"
license: "MIT"
options: 12
---

# services.weblate

## `services.weblate.enable`

Whether to enable Weblate service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/weblate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/weblate.nix)

## `services.weblate.package`

The weblate package to use.

**Type:** `package`

**Default:**

```nix
pkgs.weblate
```

**Declared in:** [nixos/modules/services/web-apps/weblate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/weblate.nix)

## `services.weblate.configurePostgresql`

Whether to enable and configure a local PostgreSQL server by creating a user and database for weblate. The default `settings` reference this database, if you disable this option you must provide a database URL in `extraConfig`.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/weblate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/weblate.nix)

## `services.weblate.djangoSecretKeyFile`

Location of the Django secret key.

This should be a path pointing to a file with secure permissions (not /nix/store).

Can be generated with `weblate-generate-secret-key` which is available as the `weblate` user.

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/web-apps/weblate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/weblate.nix)

## `services.weblate.extraConfig`

Text to append to `settings.py` Weblate configuration file.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/web-apps/weblate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/weblate.nix)

## `services.weblate.localDomain`

The domain name serving your Weblate instance.

**Type:** `string`

**Example:**

```nix
"weblate.example.org"
```

**Declared in:** [nixos/modules/services/web-apps/weblate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/weblate.nix)

## `services.weblate.smtp.enable`

Whether to enable Weblate SMTP support.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/weblate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/weblate.nix)

## `services.weblate.smtp.from`

The from address being used in sent emails.

**Type:** `string`

**Default:**

```nix
"config.services.weblate.smtp.user"
```

**Example:**

```nix
"weblate@example.com"
```

**Declared in:** [nixos/modules/services/web-apps/weblate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/weblate.nix)

## `services.weblate.smtp.host`

SMTP host used when sending emails to users.

**Type:** `string`

**Example:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/web-apps/weblate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/weblate.nix)

## `services.weblate.smtp.passwordFile`

Location of a file containing the SMTP password.

This should be a path pointing to a file with secure permissions (not /nix/store).

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/weblate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/weblate.nix)

## `services.weblate.smtp.port`

SMTP port used when sending emails to users.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
587
```

**Example:**

```nix
25
```

**Declared in:** [nixos/modules/services/web-apps/weblate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/weblate.nix)

## `services.weblate.smtp.user`

SMTP login name.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"weblate@example.org"
```

**Declared in:** [nixos/modules/services/web-apps/weblate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/weblate.nix)
