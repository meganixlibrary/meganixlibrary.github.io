---
title: "services.gerbil"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.gerbil"
license: "MIT"
options: 2
---

# services.gerbil

## `services.gerbil.environmentFile`

Path to a file containing sensitive environment variables for Gerbil. See the [Gerbil Documentation](https://docs.fossorial.io/Pangolin/Configuration/config) for more information. These will overwrite anything defined in the config.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/etc/nixos/secrets/gerbil.env"
```

**Declared in:** [nixos/modules/services/networking/pangolin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/pangolin.nix)

## `services.gerbil.port`

Specifies the port to listen on for Gerbil.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
3004
```

**Declared in:** [nixos/modules/services/networking/pangolin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/pangolin.nix)
