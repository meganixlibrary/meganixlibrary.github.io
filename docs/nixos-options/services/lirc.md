---
title: "services.lirc"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.lirc"
license: "MIT"
options: 4
---

# services.lirc

## `services.lirc.enable`

Whether to enable the LIRC daemon, to receive and send infrared signals.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/lirc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/lirc.nix)

## `services.lirc.configs`

Configurations for lircd to load, see man:lircd.conf(5) for details (`lircd.conf`)

**Type:** `list of strings concatenated with "\n"`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/hardware/lirc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/lirc.nix)

## `services.lirc.extraArguments`

Extra arguments to lircd.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/hardware/lirc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/lirc.nix)

## `services.lirc.options`

LIRC default options described in man:lircd(8) (`lirc_options.conf`)

**Type:** `strings concatenated with "\n"`

**Example:**

```nix
''
  [lircd]
  nodaemon = False
''
```

**Declared in:** [nixos/modules/services/hardware/lirc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/lirc.nix)
