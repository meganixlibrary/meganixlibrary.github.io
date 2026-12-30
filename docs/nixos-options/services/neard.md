---
title: "services.neard"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.neard"
license: "MIT"
options: 5
---

# services.neard

## `services.neard.enable`

Whether to enable neard, an NFC daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/desktops/neard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/neard.nix)

## `services.neard.settings`

Neard INI-style configuration file as a Nix attribute set.

See the upstream [configuration file](https://github.com/linux-nfc/neard/blob/master/src/main.conf).

**Type:** `open submodule of attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/desktops/neard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/neard.nix)

## `services.neard.settings.General.ConstantPoll`

Enable constant polling. Constant polling will automatically trigger a new polling loop whenever a tag or a device is no longer in the RF field.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/desktops/neard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/neard.nix)

## `services.neard.settings.General.DefaultPowered`

Automatically turn an adapter on when being discovered.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/desktops/neard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/neard.nix)

## `services.neard.settings.General.ResetOnError`

Power cycle the adapter when getting a driver error from the kernel.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/desktops/neard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/neard.nix)
