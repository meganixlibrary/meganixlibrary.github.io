---
title: "services.buffyboard"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.buffyboard"
license: "MIT"
options: 12
---

# services.buffyboard

## `services.buffyboard.enable`

Whether to enable buffyboard framebuffer keyboard (on-screen keyboard).

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/buffyboard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/buffyboard.nix)

## `services.buffyboard.package`

The buffybox package to use.

**Type:** `package`

**Default:**

```nix
pkgs.buffybox
```

**Declared in:** [nixos/modules/services/hardware/buffyboard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/buffyboard.nix)

## `services.buffyboard.configFile`

Path to an INI format configuration file to provide Buffyboard. By default, this is generated from whatever you've set in `settings`. If specified manually, then `settings` is ignored.

For an example config file see [here](https://gitlab.nura.eco/nura/buffybox/-/blob/main/buffyboard/buffyboard.conf)

**Type:** `absolute path`

**Default:**

```nix
ini.generate "buffyboard.conf" cfg.settings
```

**Declared in:** [nixos/modules/services/hardware/buffyboard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/buffyboard.nix)

## `services.buffyboard.extraFlags`

Extra CLI arguments to pass to buffyboard.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--geometry=1920x1080@640,0"
  "--dpi=192"
  "--rotate=2"
  "--verbose"
]
```

**Declared in:** [nixos/modules/services/hardware/buffyboard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/buffyboard.nix)

## `services.buffyboard.settings`

Settings to include in /etc/buffyboard.conf. Every option here is strictly optional: Buffyboard will use its own baked-in defaults for those options left unset.

**Type:** `open submodule of attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/hardware/buffyboard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/buffyboard.nix)

## `services.buffyboard.settings.input.pointer`

Enable or disable the use of a hardware mouse or other pointing device.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/hardware/buffyboard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/buffyboard.nix)

## `services.buffyboard.settings.input.touchscreen`

Enable or disable the use of the touchscreen.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/hardware/buffyboard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/buffyboard.nix)

## `services.buffyboard.settings.keyboard.haptic_feedback`

Enable or disable vibrations when pressing keys.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/hardware/buffyboard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/buffyboard.nix)

## `services.buffyboard.settings.keyboard.sticky_shift`

Changes shift key behavior. When true, the keyboard remains in uppercase mode until the shift key is pressed again (sticky). When false, the keyboard switches back to lowercase mode and the shift key deactivates after a non-modifier key is pressed.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/hardware/buffyboard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/buffyboard.nix)

## `services.buffyboard.settings.quirks.fbdev_force_refresh`

If true and using the framebuffer backend, this triggers a display refresh after every draw operation. This has a negative performance impact.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/hardware/buffyboard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/buffyboard.nix)

## `services.buffyboard.settings.quirks.ignore_unused_terminals`

If true, buffyboard won't automatically update the layout of a new terminal and draw the keyboard, if the terminal is not opened by any process. In this case SIGUSR1 should be sent to buffyboard to update the layout. This quirk was introduced to resolve a race between buffyboard and systemd-logind according to the following scenario:

- A user switches to a new virtual terminal
- Buffyboard opens the terminal and changes the number of rows
- systemd-logind sees that the terminal is opened by some other process and don't start getty@.service

The race is resolved by enabling this option and installing a drop-in file for getty@.service that sends SIGUSR1 to buffyboard.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/hardware/buffyboard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/buffyboard.nix)

## `services.buffyboard.settings.theme.default`

Selects the default theme on boot. Can be changed at runtime to the alternative theme.

**Type:** `string or one of <null>, "adwaita-dark", "breezy-dark", "breezy-light", "nord-dark", "nord-light", "pmos-dark", "pmos-light"`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/hardware/buffyboard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/buffyboard.nix)
