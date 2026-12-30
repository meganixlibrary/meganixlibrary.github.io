---
title: "services.evdevremapkeys"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.evdevremapkeys"
license: "MIT"
options: 2
---

# services.evdevremapkeys

## `services.evdevremapkeys.enable`

Whether to enable evdevremapkeys, a daemon to remap events on linux input devices.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/evdevremapkeys.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/evdevremapkeys.nix)

## `services.evdevremapkeys.settings`

config.yaml for evdevremapkeys

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/misc/evdevremapkeys.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/evdevremapkeys.nix)
