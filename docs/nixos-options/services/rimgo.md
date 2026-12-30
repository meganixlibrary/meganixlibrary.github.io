---
title: "services.rimgo"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.rimgo"
license: "MIT"
options: 5
---

# services.rimgo

## `services.rimgo.enable`

Whether to enable rimgo.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/rimgo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/rimgo.nix)

## `services.rimgo.package`

The rimgo package to use.

**Type:** `package`

**Default:**

```nix
pkgs.rimgo
```

**Declared in:** [nixos/modules/services/web-apps/rimgo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/rimgo.nix)

## `services.rimgo.settings`

Settings for rimgo, see [the official documentation](https://rimgo.codeberg.page/docs/usage/configuration/) for supported options.

**Type:** `open submodule of attribute set of string`

**Example:**

```nix
{
  PORT = 69420;
  FORCE_WEBP = "1";
}
```

**Declared in:** [nixos/modules/services/web-apps/rimgo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/rimgo.nix)

## `services.rimgo.settings.ADDRESS`

The address to listen on.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Example:**

```nix
"1.1.1.1"
```

**Declared in:** [nixos/modules/services/web-apps/rimgo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/rimgo.nix)

## `services.rimgo.settings.PORT`

The port to use.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
3000
```

**Example:**

```nix
69420
```

**Declared in:** [nixos/modules/services/web-apps/rimgo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/rimgo.nix)
