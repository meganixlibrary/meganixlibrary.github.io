---
title: "services.tzupdate"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.tzupdate"
license: "MIT"
options: 4
---

# services.tzupdate

## `services.tzupdate.enable`

Enable the tzupdate timezone updating service. This provides a one-shot service which can be activated with systemctl to update the timezone.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/tzupdate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/tzupdate.nix)

## `services.tzupdate.package`

The tzupdate package to use.

**Type:** `package`

**Default:**

```nix
pkgs.tzupdate
```

**Declared in:** [nixos/modules/services/misc/tzupdate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/tzupdate.nix)

## `services.tzupdate.timer.enable`

Enable the tzupdate timer to update the timezone automatically.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/tzupdate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/tzupdate.nix)

## `services.tzupdate.timer.interval`

The interval at which the tzupdate timer should run. See [`systemd.time(7)`](https://www.freedesktop.org/software/systemd/man/systemd.time.html) to understand the format.

**Type:** `string`

**Default:**

```nix
"hourly"
```

**Declared in:** [nixos/modules/services/misc/tzupdate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/tzupdate.nix)
