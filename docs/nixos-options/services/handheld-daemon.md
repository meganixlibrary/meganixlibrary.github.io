---
title: "services.handheld-daemon"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.handheld-daemon"
license: "MIT"
options: 7
---

# services.handheld-daemon

## `services.handheld-daemon.enable`

Whether to enable Handheld Daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/handheld-daemon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/handheld-daemon.nix)

## `services.handheld-daemon.package`

The handheld-daemon package to use.

**Type:** `package`

**Default:**

```nix
pkgs.handheld-daemon
```

**Declared in:** [nixos/modules/services/hardware/handheld-daemon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/handheld-daemon.nix)

## `services.handheld-daemon.adjustor.enable`

Whether to enable Handheld Daemon TDP control plugin.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/handheld-daemon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/handheld-daemon.nix)

## `services.handheld-daemon.adjustor.loadAcpiCallModule`

Whether to load the acpi_call kernel module. Required for TDP control by adjustor on most devices.

**Type:** `boolean`

**Declared in:** [nixos/modules/services/hardware/handheld-daemon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/handheld-daemon.nix)

## `services.handheld-daemon.ui.enable`

Whether to enable Handheld Daemon UI.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/handheld-daemon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/handheld-daemon.nix)

## `services.handheld-daemon.ui.package`

The handheld-daemon-ui package to use.

**Type:** `package`

**Default:**

```nix
pkgs.handheld-daemon-ui
```

**Declared in:** [nixos/modules/services/hardware/handheld-daemon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/handheld-daemon.nix)

## `services.handheld-daemon.user`

The user to run Handheld Daemon with.

**Type:** `string`

**Declared in:** [nixos/modules/services/hardware/handheld-daemon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/handheld-daemon.nix)
