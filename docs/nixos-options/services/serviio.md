---
title: "services.serviio"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.serviio"
license: "MIT"
options: 3
---

# services.serviio

## `services.serviio.enable`

Whether to enable the Serviio Media Server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/serviio.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/serviio.nix)

## `services.serviio.dataDir`

The directory where serviio stores its state, data, etc.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/serviio"
```

**Declared in:** [nixos/modules/services/misc/serviio.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/serviio.nix)

## `services.serviio.openFirewall`

Open ports in the firewall for the Serviio Media Server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/serviio.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/serviio.nix)
