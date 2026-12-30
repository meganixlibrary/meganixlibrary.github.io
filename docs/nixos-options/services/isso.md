---
title: "services.isso"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.isso"
license: "MIT"
options: 3
---

# services.isso

## `services.isso.enable`

Whether to enable isso, a commenting server similar to Disqus.

Note: The application's author suppose to run isso behind a reverse proxy. The embedded solution offered by NixOS is also only suitable for small installations below 20 requests per second .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/isso.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/isso.nix)

## `services.isso.secretFile`

A file containing secrets as environment variables that will be used in the configuration. See [the documentation](https://isso-comments.de/docs/reference/server-config/#environment-variables) for details.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/isso.env"
```

**Declared in:** [nixos/modules/services/web-apps/isso.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/isso.nix)

## `services.isso.settings`

Configuration for `isso`.

See [Isso Server Configuration](https://posativ.org/isso/docs/configuration/server/) for supported values. You can set secrets using the secretFile option with environment variables following [the documentation](https://isso-comments.de/docs/reference/server-config/#environment-variables).

**Type:** `open submodule of attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Example:**

```nix
{
  general = {
    host = "http://localhost";
  };
}
```

**Declared in:** [nixos/modules/services/web-apps/isso.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/isso.nix)
