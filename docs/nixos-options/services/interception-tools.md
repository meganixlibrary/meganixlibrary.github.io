---
title: "services.interception-tools"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.interception-tools"
license: "MIT"
options: 3
---

# services.interception-tools

## `services.interception-tools.enable`

Whether to enable the interception tools service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/hardware/interception-tools.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/interception-tools.nix)

## `services.interception-tools.plugins`

A list of interception tools plugins that will be made available to use inside the udevmon configuration.

**Type:** `list of package`

**Default:**

```nix
[ pkgs.interception-tools-plugins.caps2esc ]
```

**Declared in:** [nixos/modules/services/hardware/interception-tools.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/interception-tools.nix)

## `services.interception-tools.udevmonConfig`

String of udevmon YAML configuration, or path to a udevmon YAML configuration file.

**Type:** `string or absolute path`

**Default:**

```nix
''
  - JOB: "intercept -g $DEVNODE | caps2esc | uinput -d $DEVNODE"
    DEVICE:
      EVENTS:
        EV_KEY: [KEY_CAPSLOCK, KEY_ESC]
''
```

**Example:**

```nix
''
  - JOB: "intercept -g $DEVNODE | y2z | x2y | uinput -d $DEVNODE"
    DEVICE:
      EVENTS:
        EV_KEY: [KEY_X, KEY_Y]
''
```

**Declared in:** [nixos/modules/services/hardware/interception-tools.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/interception-tools.nix)
