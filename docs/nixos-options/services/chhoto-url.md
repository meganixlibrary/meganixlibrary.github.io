---
title: "services.chhoto-url"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.chhoto-url"
license: "MIT"
options: 18
---

# services.chhoto-url

## `services.chhoto-url.enable`

Whether to enable Chhoto URL.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/chhoto-url.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/chhoto-url.nix)

## `services.chhoto-url.package`

The chhoto-url package to use.

**Type:** `package`

**Default:**

```nix
pkgs.chhoto-url
```

**Declared in:** [nixos/modules/services/web-apps/chhoto-url.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/chhoto-url.nix)

## `services.chhoto-url.environmentFiles`

Files to load environment variables from in addition to [`services.chhoto-url.settings`](#serviceschhoto-urlsettings). This is useful to avoid putting secrets into the nix store. See <https://github.com/SinTan1729/chhoto-url/blob/main/docs/INSTALLATION.md#configuration-options> for a list of options.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "/run/secrets/chhoto-url.env"
]
```

**Declared in:** [nixos/modules/services/web-apps/chhoto-url.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/chhoto-url.nix)

## `services.chhoto-url.settings`

Configuration of Chhoto URL. See <https://github.com/SinTan1729/chhoto-url/blob/main/docs/INSTALLATION.md#configuration-options> for a list of options.

**Type:** `open submodule of attribute set of (string or signed integer or boolean)`

**Example:**

```nix
{
  port = 4567;
}
```

**Declared in:** [nixos/modules/services/web-apps/chhoto-url.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/chhoto-url.nix)

## `services.chhoto-url.settings.allow_capital_letters`

Whether to allow capital letters in slugs.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/chhoto-url.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/chhoto-url.nix)

## `services.chhoto-url.settings.cache_control_header`

The Cache-Control header to send.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"no-cache, private"
```

**Declared in:** [nixos/modules/services/web-apps/chhoto-url.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/chhoto-url.nix)

## `services.chhoto-url.settings.custom_landing_directory`

The path of a directory which contains a custom landing page.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/chhoto-url.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/chhoto-url.nix)

## `services.chhoto-url.settings.db_url`

The path of the sqlite database.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/chhoto-url/urls.sqlite"
```

**Declared in:** [nixos/modules/services/web-apps/chhoto-url.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/chhoto-url.nix)

## `services.chhoto-url.settings.disable_frontend`

Whether to disable the frontend.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/chhoto-url.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/chhoto-url.nix)

## `services.chhoto-url.settings.hash_algorithm`

The hash algorithm to use for passwords and API keys. Set to `null` if you want to provide these secrets as plaintext.

**Type:** `null or value "Argon2" (singular enum)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/chhoto-url.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/chhoto-url.nix)

## `services.chhoto-url.settings.port`

The port to listen on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Example:**

```nix
4567
```

**Declared in:** [nixos/modules/services/web-apps/chhoto-url.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/chhoto-url.nix)

## `services.chhoto-url.settings.public_mode`

Whether to enable public mode.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/chhoto-url.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/chhoto-url.nix)

## `services.chhoto-url.settings.public_mode_expiry_delay`

The maximum expiry delay in seconds to force in public mode.

**Type:** `null or (unsigned integer, meaning >=0)`

**Default:**

```nix
null
```

**Example:**

```nix
3600
```

**Declared in:** [nixos/modules/services/web-apps/chhoto-url.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/chhoto-url.nix)

## `services.chhoto-url.settings.redirect_method`

The redirect method to use.

**Type:** `one of "TEMPORARY", "PERMANENT"`

**Default:**

```nix
"PERMANENT"
```

**Declared in:** [nixos/modules/services/web-apps/chhoto-url.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/chhoto-url.nix)

## `services.chhoto-url.settings.site_url`

The URL under which Chhoto URL is externally reachable.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/chhoto-url.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/chhoto-url.nix)

## `services.chhoto-url.settings.slug_length`

The length of auto-generated slugs.

**Type:** `signed integer`

**Default:**

```nix
8
```

**Declared in:** [nixos/modules/services/web-apps/chhoto-url.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/chhoto-url.nix)

## `services.chhoto-url.settings.slug_style`

The slug style to use for auto-generated URLs.

**Type:** `one of "Pair", "UID"`

**Default:**

```nix
"Pair"
```

**Declared in:** [nixos/modules/services/web-apps/chhoto-url.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/chhoto-url.nix)

## `services.chhoto-url.settings.try_longer_slugs`

Whether to try a longer UID upon collision.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/chhoto-url.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/chhoto-url.nix)
