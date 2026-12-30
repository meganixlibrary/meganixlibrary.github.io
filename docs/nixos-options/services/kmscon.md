---
title: "services.kmscon"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.kmscon"
license: "MIT"
options: 7
---

# services.kmscon

## `services.kmscon.enable`

Whether to enable use kmscon instead of autovt.

Kmscon is a simple terminal emulator based on linux kernel mode setting (KMS). It is an attempt to replace the in-kernel VT implementation with a userspace console .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/ttys/kmscon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/ttys/kmscon.nix)

## `services.kmscon.package`

The kmscon package to use.

**Type:** `package`

**Default:**

```nix
pkgs.kmscon
```

**Declared in:** [nixos/modules/services/ttys/kmscon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/ttys/kmscon.nix)

## `services.kmscon.config`

Configuration for kmscon. See `kmscon.conf(5)` for available options.

**Type:** `open submodule of attribute set of (boolean or signed integer or string)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/ttys/kmscon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/ttys/kmscon.nix)

## `services.kmscon.config.hwaccel`

Whether to enable use hardware acceleration for rendering.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/ttys/kmscon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/ttys/kmscon.nix)

## `services.kmscon.config.libseat`

Whether to enable use libseat for seat management.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/ttys/kmscon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/ttys/kmscon.nix)

## `services.kmscon.extraOptions`

Extra flags to pass to kmscon.

**Type:** `strings concatenated with " "`

**Default:**

```nix
""
```

**Example:**

```nix
"--term xterm-256color"
```

**Declared in:** [nixos/modules/services/ttys/kmscon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/ttys/kmscon.nix)

## `services.kmscon.useXkbConfig`

Whether to enable configure keymap from xserver keyboard settings.

If enabled, configurations under `services.xserver.xkb` will be injected into kmscon's configuration .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/ttys/kmscon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/ttys/kmscon.nix)
