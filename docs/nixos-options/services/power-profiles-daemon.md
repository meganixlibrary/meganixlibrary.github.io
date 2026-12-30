---
title: "services.power-profiles-daemon"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.power-profiles-daemon"
license: "MIT"
options: 2
---

# services.power-profiles-daemon

## `services.power-profiles-daemon.enable`

Whether to enable power-profiles-daemon, a DBus daemon that allows changing system behavior based upon user-selected power profiles.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/hardware/power-profiles-daemon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/power-profiles-daemon.nix)

## `services.power-profiles-daemon.package`

The power-profiles-daemon package to use.

**Type:** `package`

**Default:**

```nix
pkgs.power-profiles-daemon
```

**Declared in:** [nixos/modules/services/hardware/power-profiles-daemon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/power-profiles-daemon.nix)
