---
title: "services.triggerhappy"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.triggerhappy"
license: "MIT"
options: 7
---

# services.triggerhappy

## `services.triggerhappy.enable`

Whether to enable the `triggerhappy` hotkey daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/hardware/triggerhappy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/triggerhappy.nix)

## `services.triggerhappy.bindings`

Key bindings for `triggerhappy`.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ { keys = ["PLAYPAUSE"];  cmd = "${lib.getExe pkgs.mpc} -q toggle"; } ]
```

**Declared in:** [nixos/modules/services/hardware/triggerhappy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/triggerhappy.nix)

## `services.triggerhappy.bindings.*.cmd`

What to run.

**Type:** `string`

**Declared in:** [nixos/modules/services/hardware/triggerhappy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/triggerhappy.nix)

## `services.triggerhappy.bindings.*.event`

Event to match.

**Type:** `one of "press", "hold", "release"`

**Default:**

```nix
"press"
```

**Declared in:** [nixos/modules/services/hardware/triggerhappy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/triggerhappy.nix)

## `services.triggerhappy.bindings.*.keys`

List of keys to match. Key names as defined in linux/input-event-codes.h

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/hardware/triggerhappy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/triggerhappy.nix)

## `services.triggerhappy.extraConfig`

Literal contents to append to the end of `triggerhappy` configuration file.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/hardware/triggerhappy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/triggerhappy.nix)

## `services.triggerhappy.user`

User account under which `triggerhappy` runs.

**Type:** `string`

**Default:**

```nix
"nobody"
```

**Example:**

```nix
"root"
```

**Declared in:** [nixos/modules/services/hardware/triggerhappy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/triggerhappy.nix)
