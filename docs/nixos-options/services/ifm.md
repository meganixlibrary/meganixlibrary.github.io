---
title: "services.ifm"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.ifm"
license: "MIT"
options: 5
---

# services.ifm

## `services.ifm.enable`

Whether to enable Improved file manager, a single-file web-based filemanager

Lightweight and minimal, served using PHP's built-in server .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/ifm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/ifm.nix)

## `services.ifm.dataDir`

Directory to serve throught the file managing service

**Type:** `string`

**Declared in:** [nixos/modules/services/web-apps/ifm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/ifm.nix)

## `services.ifm.listenAddress`

Address on which the service is listening

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Example:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/web-apps/ifm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/ifm.nix)

## `services.ifm.port`

Port on which to serve the IFM service

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
9090
```

**Declared in:** [nixos/modules/services/web-apps/ifm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/ifm.nix)

## `services.ifm.settings`

Configuration of the IFM service.

See [the documentation](https://github.com/misterunknown/ifm/wiki/Configuration) for available options and default values.

**Type:** `attribute set of anything`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  IFM_GUI_SHOWPATH = 0;
}
```

**Declared in:** [nixos/modules/services/web-apps/ifm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/ifm.nix)
