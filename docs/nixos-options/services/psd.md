---
title: "services.psd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.psd"
license: "MIT"
options: 2
---

# services.psd

## `services.psd.enable`

Whether to enable the Profile Sync daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/desktops/profile-sync-daemon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/profile-sync-daemon.nix)

## `services.psd.resyncTimer`

The amount of time to wait before syncing browser profiles back to the disk.

Takes a systemd.unit time span. The time unit defaults to seconds if omitted.

**Type:** `string`

**Default:**

```nix
"1h"
```

**Example:**

```nix
"1h 30min"
```

**Declared in:** [nixos/modules/services/desktops/profile-sync-daemon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/profile-sync-daemon.nix)
