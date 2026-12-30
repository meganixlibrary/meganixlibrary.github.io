---
title: "services.photonvision"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.photonvision"
license: "MIT"
options: 3
---

# services.photonvision

## `services.photonvision.enable`

Whether to enable PhotonVision.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/video/photonvision.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/photonvision.nix)

## `services.photonvision.package`

The photonvision package to use.

**Type:** `package`

**Default:**

```nix
pkgs.photonvision
```

**Declared in:** [nixos/modules/services/video/photonvision.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/photonvision.nix)

## `services.photonvision.openFirewall`

Whether to open the required ports in the firewall.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/video/photonvision.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/photonvision.nix)
