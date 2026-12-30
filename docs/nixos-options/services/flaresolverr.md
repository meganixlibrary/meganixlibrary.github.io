---
title: "services.flaresolverr"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.flaresolverr"
license: "MIT"
options: 4
---

# services.flaresolverr

## `services.flaresolverr.enable`

Whether to enable FlareSolverr, a proxy server to bypass Cloudflare protection.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/flaresolverr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/flaresolverr.nix)

## `services.flaresolverr.package`

The flaresolverr package to use.

**Type:** `package`

**Default:**

```nix
pkgs.flaresolverr
```

**Declared in:** [nixos/modules/services/misc/flaresolverr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/flaresolverr.nix)

## `services.flaresolverr.openFirewall`

Open the port in the firewall for FlareSolverr.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/flaresolverr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/flaresolverr.nix)

## `services.flaresolverr.port`

The port on which FlareSolverr will listen for incoming HTTP traffic.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8191
```

**Declared in:** [nixos/modules/services/misc/flaresolverr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/flaresolverr.nix)
