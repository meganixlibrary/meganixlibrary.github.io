---
title: "services.actkbd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.actkbd"
license: "MIT"
options: 7
---

# services.actkbd

## `services.actkbd.enable`

Whether to enable the `actkbd` key mapping daemon.

Turning this on will start an `actkbd` instance for every evdev input that has at least one key (which is okay even for systems with tiny memory footprint, since actkbd normally uses \<100 bytes of memory per instance).

This allows binding keys globally without the need for e.g. X11.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/hardware/actkbd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/actkbd.nix)

## `services.actkbd.bindings`

Key bindings for `actkbd`.

See `actkbd` `README` for documentation.

The example shows a piece of what `sound.mediaKeys.enable` does when enabled.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ { keys = [ 113 ]; events = [ "key" ]; command = "${pkgs.alsa-utils}/bin/amixer -q set Master toggle"; }
]
```

**Declared in:** [nixos/modules/services/hardware/actkbd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/actkbd.nix)

## `services.actkbd.bindings.*.attributes`

List of attributes.

**Type:** `list of string`

**Default:**

```nix
[
  "exec"
]
```

**Declared in:** [nixos/modules/services/hardware/actkbd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/actkbd.nix)

## `services.actkbd.bindings.*.command`

What to run.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/hardware/actkbd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/actkbd.nix)

## `services.actkbd.bindings.*.events`

List of events to match.

**Type:** `list of (one of "key", "rep", "rel")`

**Default:**

```nix
[
  "key"
]
```

**Declared in:** [nixos/modules/services/hardware/actkbd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/actkbd.nix)

## `services.actkbd.bindings.*.keys`

List of keycodes to match.

**Type:** `list of signed integer`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/hardware/actkbd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/actkbd.nix)

## `services.actkbd.extraConfig`

Literal contents to append to the end of actkbd configuration file.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/hardware/actkbd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/actkbd.nix)
