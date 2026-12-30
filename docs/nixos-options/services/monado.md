---
title: "services.monado"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.monado"
license: "MIT"
options: 5
---

# services.monado

## `services.monado.enable`

Whether to enable Monado user service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/monado.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/monado.nix)

## `services.monado.package`

The monado package to use.

**Type:** `package`

**Default:**

```nix
pkgs.monado
```

**Declared in:** [nixos/modules/services/hardware/monado.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/monado.nix)

## `services.monado.defaultRuntime`

Whether to enable Monado as the default OpenXR runtime on the system.

Note that applications can bypass this option by setting an active runtime in a writable XDG_CONFIG_DIRS location like `~/.config`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/monado.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/monado.nix)

## `services.monado.forceDefaultRuntime`

Whether to ensure that Monado is the active runtime set for the current user.

This replaces the file `XDG_CONFIG_HOME/openxr/1/active_runtime.json` when starting the service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/monado.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/monado.nix)

## `services.monado.highPriority`

Whether to enable high priority capability for monado-service.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/monado.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/monado.nix)
