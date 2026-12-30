---
title: "services.govee2mqtt"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.govee2mqtt"
license: "MIT"
options: 6
---

# services.govee2mqtt

## `services.govee2mqtt.enable`

Whether to enable Govee2MQTT.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/home-automation/govee2mqtt.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/govee2mqtt.nix)

## `services.govee2mqtt.package`

The govee2mqtt package to use.

**Type:** `package`

**Default:**

```nix
pkgs.govee2mqtt
```

**Declared in:** [nixos/modules/services/home-automation/govee2mqtt.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/govee2mqtt.nix)

## `services.govee2mqtt.environmentFile`

Environment file as defined in [`systemd.exec(5)`](https://www.freedesktop.org/software/systemd/man/systemd.exec.html).

See upstream documentation <https://github.com/wez/govee2mqtt/blob/main/docs/CONFIG.md>.

**Type:** `absolute path`

**Example:**

```nix
"/var/lib/govee2mqtt/govee2mqtt.env"
```

**Declared in:** [nixos/modules/services/home-automation/govee2mqtt.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/govee2mqtt.nix)

## `services.govee2mqtt.extraArgs`

Extra arguments to pass to `govee serve`. See `govee serve --help` for available arguments.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--http-port=9876"
]
```

**Declared in:** [nixos/modules/services/home-automation/govee2mqtt.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/govee2mqtt.nix)

## `services.govee2mqtt.group`

Group under which Govee2MQTT should run.

**Type:** `string`

**Default:**

```nix
"govee2mqtt"
```

**Declared in:** [nixos/modules/services/home-automation/govee2mqtt.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/govee2mqtt.nix)

## `services.govee2mqtt.user`

User under which Govee2MQTT should run.

**Type:** `string`

**Default:**

```nix
"govee2mqtt"
```

**Declared in:** [nixos/modules/services/home-automation/govee2mqtt.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/govee2mqtt.nix)
