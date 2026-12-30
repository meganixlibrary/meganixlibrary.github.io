---
title: "services.whoogle-search"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.whoogle-search"
license: "MIT"
options: 4
---

# services.whoogle-search

## `services.whoogle-search.enable`

Whether to enable Whoogle, a metasearch engine.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/whoogle-search.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/whoogle-search.nix)

## `services.whoogle-search.extraEnv`

Extra environment variables to pass to Whoogle, see https://github.com/benbusby/whoogle-search?tab=readme-ov-file#environment-variables

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/whoogle-search.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/whoogle-search.nix)

## `services.whoogle-search.listenAddress`

Address to listen on for the web interface.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/networking/whoogle-search.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/whoogle-search.nix)

## `services.whoogle-search.port`

Port to listen on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
5000
```

**Declared in:** [nixos/modules/services/networking/whoogle-search.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/whoogle-search.nix)
