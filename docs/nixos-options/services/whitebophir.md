---
title: "services.whitebophir"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.whitebophir"
license: "MIT"
options: 4
---

# services.whitebophir

## `services.whitebophir.enable`

Whether to enable whitebophir, an online collaborative whiteboard server (persistent state will be maintained under `/var/lib/whitebophir`).

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/whitebophir.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/whitebophir.nix)

## `services.whitebophir.package`

The whitebophir package to use.

**Type:** `package`

**Default:**

```nix
pkgs.whitebophir
```

**Declared in:** [nixos/modules/services/web-apps/whitebophir.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/whitebophir.nix)

## `services.whitebophir.listenAddress`

Address to listen on (use 0.0.0.0 to allow access from any address).

**Type:** `string`

**Default:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/web-apps/whitebophir.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/whitebophir.nix)

## `services.whitebophir.port`

Port to bind to.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
5001
```

**Declared in:** [nixos/modules/services/web-apps/whitebophir.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/whitebophir.nix)
