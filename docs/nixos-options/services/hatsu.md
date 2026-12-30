---
title: "services.hatsu"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.hatsu"
license: "MIT"
options: 8
---

# services.hatsu

## `services.hatsu.enable`

Whether to enable Self-hosted and fully-automated ActivityPub bridge for static sites.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/hatsu.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/hatsu.nix)

## `services.hatsu.package`

The hatsu package to use.

**Type:** `package`

**Default:**

```nix
pkgs.hatsu
```

**Declared in:** [nixos/modules/services/web-apps/hatsu.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/hatsu.nix)

## `services.hatsu.settings`

Configuration for Hatsu, see <https://hatsu.cli.rs/admins/environments.html> for supported values.

**Type:** `open submodule of attribute set of (null or boolean or signed integer or 16 bit unsigned integer; between 0 and 65535 (both inclusive) or string)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/hatsu.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/hatsu.nix)

## `services.hatsu.settings.HATSU_DATABASE_URL`

Database URL.

**Type:** `string`

**Default:**

```nix
"sqlite:///var/lib/hatsu/hatsu.sqlite?mode=rwc"
```

**Example:**

```nix
"postgres://username:password@host/database"
```

**Declared in:** [nixos/modules/services/web-apps/hatsu.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/hatsu.nix)

## `services.hatsu.settings.HATSU_DOMAIN`

The domain name of your instance (eg 'hatsu.local').

**Type:** `string`

**Declared in:** [nixos/modules/services/web-apps/hatsu.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/hatsu.nix)

## `services.hatsu.settings.HATSU_LISTEN_HOST`

Host where hatsu should listen for incoming requests.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/web-apps/hatsu.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/hatsu.nix)

## `services.hatsu.settings.HATSU_LISTEN_PORT`

Port where hatsu should listen for incoming requests.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
3939
```

**Declared in:** [nixos/modules/services/web-apps/hatsu.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/hatsu.nix)

## `services.hatsu.settings.HATSU_PRIMARY_ACCOUNT`

The primary account of your instance (eg 'example.com').

**Type:** `string`

**Declared in:** [nixos/modules/services/web-apps/hatsu.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/hatsu.nix)
