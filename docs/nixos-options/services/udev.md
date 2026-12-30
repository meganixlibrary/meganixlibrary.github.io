---
title: "services.udev"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.udev"
license: "MIT"
options: 5
---

# services.udev

## `services.udev.enable`

Whether to enable udev, a device manager for the Linux kernel.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/udev.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/udev.nix)

## `services.udev.packages`

List of packages containing `udev` rules. All files found in `«pkg»/etc/udev/rules.d` and `«pkg»/lib/udev/rules.d` will be included.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/hardware/udev.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/udev.nix)

## `services.udev.extraHwdb`

Additional `hwdb` files. They'll be written into file `99-local.hwdb`. Thus they are read after all other files.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  evdev:input:b0003v05AFp8277*
    KEYBOARD_KEY_70039=leftalt
    KEYBOARD_KEY_700e2=leftctrl
''
```

**Declared in:** [nixos/modules/services/hardware/udev.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/udev.nix)

## `services.udev.extraRules`

Additional `udev` rules. They'll be written into file `99-local.rules`. Thus they are read and applied after all other rules.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  ENV{ID_VENDOR_ID}=="046d", ENV{ID_MODEL_ID}=="0825", ENV{PULSE_IGNORE}="1"
''
```

**Declared in:** [nixos/modules/services/hardware/udev.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/udev.nix)

## `services.udev.path`

Packages added to the `PATH` environment variable when executing programs from Udev rules.

coreutils, gnu{sed,grep}, util-linux and config.systemd.package are automatically included.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/hardware/udev.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/udev.nix)
