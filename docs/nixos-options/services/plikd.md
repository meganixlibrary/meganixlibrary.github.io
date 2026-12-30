---
title: "services.plikd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.plikd"
license: "MIT"
options: 3
---

# services.plikd

## `services.plikd.enable`

Whether to enable plikd, a temporary file upload system.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/plikd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/plikd.nix)

## `services.plikd.openFirewall`

Open ports in the firewall for the plikd.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/plikd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/plikd.nix)

## `services.plikd.settings`

Configuration for plikd, see <https://github.com/root-gg/plik/blob/master/server/plikd.cfg> for supported values.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/misc/plikd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/plikd.nix)
