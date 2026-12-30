---
title: "services.roon-bridge"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.roon-bridge"
license: "MIT"
options: 4
---

# services.roon-bridge

## `services.roon-bridge.enable`

Whether to enable Roon Bridge.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/audio/roon-bridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/roon-bridge.nix)

## `services.roon-bridge.group`

Group to run the Roon Bridge as.

**Type:** `string`

**Default:**

```nix
"roon-bridge"
```

**Declared in:** [nixos/modules/services/audio/roon-bridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/roon-bridge.nix)

## `services.roon-bridge.openFirewall`

Open ports in the firewall for the bridge.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/audio/roon-bridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/roon-bridge.nix)

## `services.roon-bridge.user`

User to run the Roon bridge as.

**Type:** `string`

**Default:**

```nix
"roon-bridge"
```

**Declared in:** [nixos/modules/services/audio/roon-bridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/roon-bridge.nix)
