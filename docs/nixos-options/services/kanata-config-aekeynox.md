---
title: "services.kanata-config-aekeynox"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.kanata-config-aekeynox"
license: "MIT"
options: 14
---

# services.kanata-config-aekeynox

## `services.kanata-config-aekeynox.enable`

Whether to enable the Arsenik keymap, implemented with kanata.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/kanata-config-aekeynox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/kanata-config-aekeynox.nix)

## `services.kanata-config-aekeynox.package`

The kanata-config-aekeynox package to use.

**Type:** `package`

**Default:**

```nix
pkgs.kanata-config-aekeynox
```

**Declared in:** [nixos/modules/services/hardware/kanata-config-aekeynox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/kanata-config-aekeynox.nix)

## `services.kanata-config-aekeynox.base`

The `Base` layer can be either:

- the hardware layout (`base.kbd`) => your keyboard follows the host layout (= default behavior), which is defined in your system settings.

- an emulated layout (`base/*.kbd`) => your keyboard follows this emulated layout instead of the host layout. /!\\ This works perfectly with ASCII layout such as QWERTY ANSI, but has limitations with non-ASCII layouts. /!\\ Make sure that the expected host layout (e.g. QWERTY, AZERTY) has been selected in `hostLayout`.

- `base`: no emulation

- `base/colemak`: QWERTY to Colemak

- `base/colemak_dh`: QWERTY to Colemak-DH

- `base/dvorak`: QWERTY to Dvorak

- `base/ergol`: AZERTY to Ergo-L

- `base/lafayette`: AZERTY to QWERTY-Lafayette

**Type:** `one of "base", "base/colemak", "base/colemak_dh", "base/dvorak", "base/ergol", "base/lafayette"`

**Default:**

```nix
"base"
```

**Declared in:** [nixos/modules/services/hardware/kanata-config-aekeynox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/kanata-config-aekeynox.nix)

## `services.kanata-config-aekeynox.devices`

Paths to keyboard devices.

An empty list, the default value, lets kanata detect which input devices are keyboards and intercept them all.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "/dev/input/by-id/usb-0000_0000-event-kbd"
]
```

**Declared in:** [nixos/modules/services/hardware/kanata-config-aekeynox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/kanata-config-aekeynox.nix)

## `services.kanata-config-aekeynox.fingerAssignment`

Angle-mods can be enabled here, i.e. ZXCVB can be shifted to the left. More details here: <https://colemakmods.github.io/ergonomic-mods/angle.html>

- `layout`: standard finger assignment
- `layout_anglemod`: ZXCVB are shifted to the left
- `layout_wide_anglemod`: angle-mod + right hand shifted by one key

**Type:** `one of "layout", "layout_anglemod", "layout_wide_anglemod"`

**Default:**

```nix
"layout"
```

**Declared in:** [nixos/modules/services/hardware/kanata-config-aekeynox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/kanata-config-aekeynox.nix)

## `services.kanata-config-aekeynox.flavor`

Dual keys can be enabled here:

- `EZ`: no dual keys = standard keyboard behavior

- `TT`: thumb-taps

  - the right thumb key brings the `Symbols` layer
  - a long press on the space bar brings the `Navigation` layer
  - a quick tap on the left/right thumb key makes Backspace/Enter

- `HRM`: thumb-taps + home row mods

  - the left thumb key becomes Shift
  - SDF/JKL become Meta/Ctrl/Alt when held

- `flavor_ez`: standard keyboard behavior

- `flavor_tt`: thumb taps

- `flavor_hrm`: thumb taps + home row mods

Note: the other layers are only reachable with `flavor_tt` or `flavor_hrm`.

**Type:** `one of "flavor_ez", "flavor_tt", "flavor_hrm"`

**Default:**

```nix
"flavor_ez"
```

**Declared in:** [nixos/modules/services/hardware/kanata-config-aekeynox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/kanata-config-aekeynox.nix)

## `services.kanata-config-aekeynox.geometry`

Pick the configuration matching your keyboard: ISO (a.k.a. 102/105 keys) or ANSI (a.k.a. 101/104 keys). If the key next to the left Shift is `Z`, your keyboard is ANSI.

**Type:** `one of "iso", "ansi"`

**Default:**

```nix
"iso"
```

**Declared in:** [nixos/modules/services/hardware/kanata-config-aekeynox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/kanata-config-aekeynox.nix)

## `services.kanata-config-aekeynox.holdingTerm`

Maximum press time (ms) for "hold-preferred" dual keys: Enter and Backspace. Above this value, these keys just behave as modifiers (Shift and Symbols). Keep this value low if you trigger Enter by mistake.

**Type:** `positive integer, meaning >0`

**Default:**

```nix
150
```

**Declared in:** [nixos/modules/services/hardware/kanata-config-aekeynox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/kanata-config-aekeynox.nix)

## `services.kanata-config-aekeynox.hostLayout`

The whole `Symbols` layer and some `Navigation` shortcuts depend on the host keyboard layout, i.e. the layout defined in your system settings. Pick your aliases accordingly.

**Type:** `one of "qwerty", "qwertz", "azerty", "lafayette", "ergol", "bepo"`

**Default:**

```nix
"qwerty"
```

**Declared in:** [nixos/modules/services/hardware/kanata-config-aekeynox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/kanata-config-aekeynox.nix)

## `services.kanata-config-aekeynox.navigation`

Triggered by a long press on the spacebar.

- `navigation`: arrows on ESDF, NumPad under the right hand
- `navigation_vim`: arrows on HJKL, advanced keys under the left hand

**Type:** `one of "navigation", "navigation_vim"`

**Default:**

```nix
"navigation"
```

**Declared in:** [nixos/modules/services/hardware/kanata-config-aekeynox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/kanata-config-aekeynox.nix)

## `services.kanata-config-aekeynox.numbers`

Triggered by Sym+Shift.

- `numpad`: right-hand numpad, like on the default Navigation layer
- `numrow`: numbers on the home row, Shift+numbers on the top row

**Type:** `one of "numpad", "numrow"`

**Default:**

```nix
"numpad"
```

**Declared in:** [nixos/modules/services/hardware/kanata-config-aekeynox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/kanata-config-aekeynox.nix)

## `services.kanata-config-aekeynox.quickTap`

Maximum time (ms) for a double key press to enable repetitions.

**Type:** `positive integer, meaning >0`

**Default:**

```nix
200
```

**Declared in:** [nixos/modules/services/hardware/kanata-config-aekeynox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/kanata-config-aekeynox.nix)

## `services.kanata-config-aekeynox.symbols`

Triggered by Sym (right thumb key).

- by default, brings a Symbols layer

- with the `altgr` variant, the right thumb key becomes AltGr/Option

- `symbols`: programming symbols

- `symbols_altgr`: AltGr/Option layer

**Type:** `one of "symbols", "symbols_altgr"`

**Default:**

```nix
"symbols"
```

**Declared in:** [nixos/modules/services/hardware/kanata-config-aekeynox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/kanata-config-aekeynox.nix)

## `services.kanata-config-aekeynox.tappingTerm`

Minimum press time (ms) for "tap-preferred" dual keys: Nav and homerow mods. Below this value, these keys just produce Space or a homerow letter. Keep this value high if you struggle with home row mods.

**Type:** `positive integer, meaning >0`

**Default:**

```nix
300
```

**Declared in:** [nixos/modules/services/hardware/kanata-config-aekeynox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/kanata-config-aekeynox.nix)
