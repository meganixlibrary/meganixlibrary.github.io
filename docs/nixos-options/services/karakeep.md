---
title: "services.karakeep"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.karakeep"
license: "MIT"
options: 8
---

# services.karakeep

## `services.karakeep.enable`

Whether to enable Enable the Karakeep service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/karakeep.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/karakeep.nix)

## `services.karakeep.package`

The karakeep package to use.

**Type:** `package`

**Default:**

```nix
pkgs.karakeep
```

**Declared in:** [nixos/modules/services/web-apps/karakeep.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/karakeep.nix)

## `services.karakeep.browser.enable`

Enable the karakeep-browser service that runs a chromium instance in the background with debugging ports exposed. This is necessary for certain features like screenshots.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/karakeep.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/karakeep.nix)

## `services.karakeep.browser.exe`

The browser executable (must be Chrome-like).

**Type:** `string`

**Default:**

```nix
${pkgs.chromium}/bin/chromium
```

**Example:**

```nix
${pkgs.google-chrome}/bin/google-chrome-stable
```

**Declared in:** [nixos/modules/services/web-apps/karakeep.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/karakeep.nix)

## `services.karakeep.browser.port`

The port the browser should run on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
9222
```

**Declared in:** [nixos/modules/services/web-apps/karakeep.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/karakeep.nix)

## `services.karakeep.environmentFile`

An optional path to an environment file that will be used in the web and workers services. This is useful for loading private keys.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/var/lib/karakeep/secrets.env"
```

**Declared in:** [nixos/modules/services/web-apps/karakeep.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/karakeep.nix)

## `services.karakeep.extraEnvironment`

Environment variables to pass to Karakaeep. This is how most settings can be configured. Changing DATA_DIR is possible but not supported.

See <https://docs.karakeep.app/configuration/environment-variables>

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  PORT = "1234";
  DISABLE_SIGNUPS = "true";
  DISABLE_NEW_RELEASE_CHECK = "true";
}
```

**Declared in:** [nixos/modules/services/web-apps/karakeep.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/karakeep.nix)

## `services.karakeep.meilisearch.enable`

Enable Meilisearch and configure Karakeep to use it. Meilisearch is required for text search.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/karakeep.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/karakeep.nix)
