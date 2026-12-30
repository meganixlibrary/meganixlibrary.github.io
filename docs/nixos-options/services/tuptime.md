---
title: "services.tuptime"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.tuptime"
license: "MIT"
options: 3
---

# services.tuptime

## `services.tuptime.enable`

Whether to enable the total uptime service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/tuptime.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/tuptime.nix)

## `services.tuptime.timer.enable`

Whether to regularly log uptime to detect bad shutdowns.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/tuptime.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/tuptime.nix)

## `services.tuptime.timer.period`

systemd calendar event

**Type:** `string`

**Default:**

```nix
"*:0/5"
```

**Declared in:** [nixos/modules/services/monitoring/tuptime.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/tuptime.nix)
