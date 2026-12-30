---
title: "services.cardwired"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.cardwired"
license: "MIT"
options: 8
---

# services.cardwired

## `services.cardwired.enable`

Whether to enable Cardwire eBPF-based GPU manager daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/cardwired.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/cardwired.nix)

## `services.cardwired.package`

The cardwire package to use.

**Type:** `package`

**Default:**

```nix
pkgs.cardwire
```

**Declared in:** [nixos/modules/services/hardware/cardwired.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/cardwired.nix)

## `services.cardwired.settings`

Configuration for `/etc/cardwire.toml` See <https://opengamingcollective.github.io/cardwire/getting-started/usage>

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/hardware/cardwired.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/cardwired.nix)

## `services.cardwired.settings.auto_apply_gpu_state`

Automatically restore GPU states on manual mode.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/cardwired.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/cardwired.nix)

## `services.cardwired.settings.battery_auto_switch`

Automatically switch mode on AC power.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/hardware/cardwired.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/cardwired.nix)

## `services.cardwired.settings.battery_auto_switch_mode`

The mode cardwire switches on AC power.

**Type:** `one of "integrated", "hybrid", "manual", "smart"`

**Default:**

```nix
"hybrid"
```

**Declared in:** [nixos/modules/services/hardware/cardwired.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/cardwired.nix)

## `services.cardwired.settings.experimental_nvidia_block`

Enable blocking specifics Nvidia files. This setting is experimental because these files can be shared across multiple Nvidia GPUs.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/hardware/cardwired.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/cardwired.nix)

## `services.cardwired.settings.external_display_auto_switch`

Automatically make GPUs available for displays connected to dGPU-only ports.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/hardware/cardwired.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/cardwired.nix)
