---
title: "hardware.keyboard"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=hardware.keyboard"
license: "MIT"
options: 5
---

# hardware.keyboard

## `hardware.keyboard.qmk.enable`

Whether to enable non-root access to the firmware of QMK keyboards.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/hardware/keyboard/qmk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/keyboard/qmk.nix)

## `hardware.keyboard.qmk.keychronSupport`

Whether to enable udev rules for keychron QMK based keyboards.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/hardware/keyboard/qmk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/keyboard/qmk.nix)

## `hardware.keyboard.teck.enable`

Whether to enable non-root access to the firmware of TECK keyboards.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/hardware/keyboard/teck.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/keyboard/teck.nix)

## `hardware.keyboard.uhk.enable`

Whether to enable non-root access to the firmware of UHK keyboards. You need it when you want to flash a new firmware on the keyboard. Access to the keyboard is granted to users in the "input" group. You may want to install the uhk-agent package .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/hardware/keyboard/uhk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/keyboard/uhk.nix)

## `hardware.keyboard.zsa.enable`

Whether to enable udev rules for keyboards from ZSA like the ErgoDox EZ, Planck EZ and Moonlander Mark I. You need it when you want to flash a new configuration on the keyboard or use their live training in the browser. You may want to install the wally-cli package .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/hardware/keyboard/zsa.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/keyboard/zsa.nix)
