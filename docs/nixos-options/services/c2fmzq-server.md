---
title: "services.c2fmzq-server"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.c2fmzq-server"
license: "MIT"
options: 8
---

# services.c2fmzq-server

## `services.c2fmzq-server.enable`

Whether to enable c2fmzq-server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/c2fmzq-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/c2fmzq-server.nix)

## `services.c2fmzq-server.package`

The c2fmzq package to use.

**Type:** `package`

**Default:**

```nix
pkgs.c2fmzq
```

**Declared in:** [nixos/modules/services/web-apps/c2fmzq-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/c2fmzq-server.nix)

## `services.c2fmzq-server.bindIP`

The local address to use.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/web-apps/c2fmzq-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/c2fmzq-server.nix)

## `services.c2fmzq-server.passphraseFile`

Path to file containing the database passphrase

**Type:** `string`

**Example:**

```nix
"/run/secrets/c2fmzq/pwfile"
```

**Declared in:** [nixos/modules/services/web-apps/c2fmzq-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/c2fmzq-server.nix)

## `services.c2fmzq-server.port`

The local port to use.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8080
```

**Declared in:** [nixos/modules/services/web-apps/c2fmzq-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/c2fmzq-server.nix)

## `services.c2fmzq-server.settings`

Configuration for c2FmZQ-server passed as CLI arguments. Run `c2FmZQ-server help` for supported values.

**Type:** `open submodule of attribute set of (null or boolean or signed integer or string)`

**Example:**

```nix
{
  allow-new-accounts = true;
  auto-approve-new-accounts = true;
  enable-webapp = true;
  encrypt-metadata = true;
  verbose = 3;
}
```

**Declared in:** [nixos/modules/services/web-apps/c2fmzq-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/c2fmzq-server.nix)

## `services.c2fmzq-server.settings.database`

Path of the database

**Type:** `string`

**Default:**

```nix
"%S/c2fmzq-server/data"
```

**Declared in:** [nixos/modules/services/web-apps/c2fmzq-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/c2fmzq-server.nix)

## `services.c2fmzq-server.settings.verbose`

The level of logging verbosity: 1:Error 2:Info 3:Debug

**Type:** `integer between 1 and 3 (both inclusive)`

**Default:**

```nix
2
```

**Declared in:** [nixos/modules/services/web-apps/c2fmzq-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/c2fmzq-server.nix)
