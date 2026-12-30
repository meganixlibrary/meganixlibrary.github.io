---
title: "services.nzbhydra2"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.nzbhydra2"
license: "MIT"
options: 4
---

# services.nzbhydra2

## `services.nzbhydra2.enable`

Whether to enable NZBHydra2, Usenet meta search.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/nzbhydra2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/nzbhydra2.nix)

## `services.nzbhydra2.package`

The nzbhydra2 package to use.

**Type:** `package`

**Default:**

```nix
pkgs.nzbhydra2
```

**Declared in:** [nixos/modules/services/misc/nzbhydra2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/nzbhydra2.nix)

## `services.nzbhydra2.dataDir`

The directory where NZBHydra2 stores its data files.

**Type:** `string`

**Default:**

```nix
"/var/lib/nzbhydra2"
```

**Declared in:** [nixos/modules/services/misc/nzbhydra2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/nzbhydra2.nix)

## `services.nzbhydra2.openFirewall`

Open ports in the firewall for the NZBHydra2 web interface.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/nzbhydra2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/nzbhydra2.nix)
