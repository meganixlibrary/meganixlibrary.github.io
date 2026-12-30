---
title: "services.evremap"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.evremap"
license: "MIT"
options: 11
---

# services.evremap

## `services.evremap.enable`

Whether to enable evremap, a keyboard input remapper for Linux/Wayland systems.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/evremap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/evremap.nix)

## `services.evremap.settings`

Settings for evremap.

See the [upstream documentation](https://github.com/wez/evremap/blob/master/README.md#configuration) for how to configure evremap.

**Type:** `open submodule of (TOML value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/misc/evremap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/evremap.nix)

## `services.evremap.settings.device_name`

The name of the device that should be remapped.

You can get a list of devices by running `evremap list-devices` with elevated permissions.

**Type:** `string`

**Example:**

```nix
"AT Translated Set 2 keyboard"
```

**Declared in:** [nixos/modules/services/misc/evremap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/evremap.nix)

## `services.evremap.settings.dual_role`

List of dual-role remappings that output different key sequences based on whether the input key is held or tapped.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    hold = [
      "KEY_LEFTCTRL"
    ];
    input = "KEY_CAPSLOCK";
    tap = [
      "KEY_ESC"
    ];
  }
]
```

**Declared in:** [nixos/modules/services/misc/evremap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/evremap.nix)

## `services.evremap.settings.dual_role.*.hold`

The key sequence that should be output when the input key is held.

You can get a list of keys by running `evremap list-keys`.

**Type:** `list of key ID prefixed with BTN_ or KEY_`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/misc/evremap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/evremap.nix)

## `services.evremap.settings.dual_role.*.input`

The key that should be remapped.

You can get a list of keys by running `evremap list-keys`.

**Type:** `key ID prefixed with BTN_ or KEY_`

**Declared in:** [nixos/modules/services/misc/evremap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/evremap.nix)

## `services.evremap.settings.dual_role.*.tap`

The key sequence that should be output when the input key is tapped.

You can get a list of keys by running `evremap list-keys`.

**Type:** `list of key ID prefixed with BTN_ or KEY_`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/misc/evremap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/evremap.nix)

## `services.evremap.settings.phys`

The physical device name to listen on.

This attribute may be specified to disambiguate multiple devices with the same device name. The physical device names of each device can be obtained by running `evremap list-devices` with elevated permissions.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"usb-0000:07:00.3-2.1.1/input0"
```

**Declared in:** [nixos/modules/services/misc/evremap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/evremap.nix)

## `services.evremap.settings.remap`

List of remappings.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    input = [
      "KEY_LEFTALT"
      "KEY_UP"
    ];
    output = [
      "KEY_PAGEUP"
    ];
  }
]
```

**Declared in:** [nixos/modules/services/misc/evremap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/evremap.nix)

## `services.evremap.settings.remap.*.input`

The key sequence that should be remapped.

You can get a list of keys by running `evremap list-keys`.

**Type:** `list of key ID prefixed with BTN_ or KEY_`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/misc/evremap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/evremap.nix)

## `services.evremap.settings.remap.*.output`

The key sequence that should be output when the input sequence is entered.

You can get a list of keys by running `evremap list-keys`.

**Type:** `list of key ID prefixed with BTN_ or KEY_`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/misc/evremap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/evremap.nix)
