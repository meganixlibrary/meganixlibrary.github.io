---
title: "services.seatd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.seatd"
license: "MIT"
options: 4
---

# services.seatd

## `services.seatd.enable`

Whether to enable seatd.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/desktops/seatd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/seatd.nix)

## `services.seatd.group`

Group to own the seatd socket

**Type:** `string`

**Default:**

```nix
"seat"
```

**Declared in:** [nixos/modules/services/desktops/seatd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/seatd.nix)

## `services.seatd.logLevel`

Logging verbosity

**Type:** `one of "debug", "info", "error", "silent"`

**Default:**

```nix
"info"
```

**Declared in:** [nixos/modules/services/desktops/seatd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/seatd.nix)

## `services.seatd.user`

User to own the seatd socket

**Type:** `string`

**Default:**

```nix
"root"
```

**Declared in:** [nixos/modules/services/desktops/seatd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/seatd.nix)
