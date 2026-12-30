---
title: "services.kmonad"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.kmonad"
license: "MIT"
options: 14
---

# services.kmonad

## `services.kmonad.enable`

Whether to enable KMonad: an advanced keyboard manager.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/kmonad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/kmonad.nix)

## `services.kmonad.package`

The KMonad package to use.

**Type:** `package`

**Default:**

```nix
pkgs.kmonad
```

**Declared in:** [nixos/modules/services/hardware/kmonad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/kmonad.nix)

## `services.kmonad.extraArgs`

Extra arguments to pass to KMonad.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--log-level"
  "debug"
]
```

**Declared in:** [nixos/modules/services/hardware/kmonad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/kmonad.nix)

## `services.kmonad.keyboards`

Keyboard configuration.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/hardware/kmonad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/kmonad.nix)

## `services.kmonad.keyboards.<name>.enableHardening`

Whether to enable systemd hardening.

> **Note:** If KMonad is used to execute shell commands, hardening may make some of them fail.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [nixos/modules/services/hardware/kmonad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/kmonad.nix)

## `services.kmonad.keyboards.<name>.config`

Keyboard configuration.

**Type:** `strings concatenated with "\n"`

**Declared in:** [nixos/modules/services/hardware/kmonad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/kmonad.nix)

## `services.kmonad.keyboards.<name>.defcfg.enable`

Whether to enable automatic generation of the defcfg block.

When this option is set to true, the config option for this keyboard should not include a defcfg block .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/kmonad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/kmonad.nix)

## `services.kmonad.keyboards.<name>.defcfg.allowCommands`

Whether to enable keys to run shell commands.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/kmonad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/kmonad.nix)

## `services.kmonad.keyboards.<name>.defcfg.compose.delay`

The delay (in milliseconds) between compose key sequences.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
5
```

**Declared in:** [nixos/modules/services/hardware/kmonad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/kmonad.nix)

## `services.kmonad.keyboards.<name>.defcfg.compose.key`

The (optional) compose key to use.

**Type:** `null or string`

**Default:**

```nix
"ralt"
```

**Declared in:** [nixos/modules/services/hardware/kmonad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/kmonad.nix)

## `services.kmonad.keyboards.<name>.defcfg.fallthrough`

Whether to enable re-emitting unhandled key events.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/kmonad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/kmonad.nix)

## `services.kmonad.keyboards.<name>.device`

Path to the keyboard's device file.

**Type:** `absolute path`

**Example:**

```nix
"/dev/input/by-id/some-dev"
```

**Declared in:** [nixos/modules/services/hardware/kmonad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/kmonad.nix)

## `services.kmonad.keyboards.<name>.extraGroups`

Extra permission groups to attach to the KMonad instance for this keyboard.

Since KMonad runs as an unprivileged user, it may sometimes need extra permissions in order to read the keyboard device file. If your keyboard's device file isn't in the input group, you'll need to list its group in this option.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/hardware/kmonad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/kmonad.nix)

## `services.kmonad.keyboards.<name>.name`

Keyboard name.

**Type:** `string`

**Default:**

```nix
"‹name›"
```

**Example:**

```nix
"laptop-internal"
```

**Declared in:** [nixos/modules/services/hardware/kmonad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/kmonad.nix)
