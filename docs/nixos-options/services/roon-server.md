---
title: "services.roon-server"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.roon-server"
license: "MIT"
options: 5
---

# services.roon-server

## `services.roon-server.enable`

Whether to enable Roon Server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/audio/roon-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/roon-server.nix)

## `services.roon-server.package`

The roon-server package to use.

**Type:** `package`

**Default:**

```nix
pkgs.roon-server
```

**Declared in:** [nixos/modules/services/audio/roon-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/roon-server.nix)

## `services.roon-server.group`

Group to run the Roon Server as.

**Type:** `string`

**Default:**

```nix
"roon-server"
```

**Declared in:** [nixos/modules/services/audio/roon-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/roon-server.nix)

## `services.roon-server.openFirewall`

Open ports in the firewall for the server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/audio/roon-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/roon-server.nix)

## `services.roon-server.user`

User to run the Roon Server as.

**Type:** `string`

**Default:**

```nix
"roon-server"
```

**Declared in:** [nixos/modules/services/audio/roon-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/roon-server.nix)
