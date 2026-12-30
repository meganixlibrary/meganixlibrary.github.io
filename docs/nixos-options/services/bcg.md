---
title: "services.bcg"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.bcg"
license: "MIT"
options: 21
---

# services.bcg

## `services.bcg.enable`

Whether to enable BigClown gateway.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/bcg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/bcg.nix)

## `services.bcg.package`

The bcg package to use.

**Type:** `package`

**Default:**

```nix
pkgs.python3Packages.bcg
```

**Declared in:** [nixos/modules/services/misc/bcg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/bcg.nix)

## `services.bcg.automaticRemoveKitFromNames`

Automatically remove kits.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/bcg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/bcg.nix)

## `services.bcg.automaticRenameGenericNodes`

Automatically rename generic nodes.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/bcg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/bcg.nix)

## `services.bcg.automaticRenameKitNodes`

Automatically rename kit's nodes.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/bcg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/bcg.nix)

## `services.bcg.automaticRenameNodes`

Automatically rename all nodes.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/bcg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/bcg.nix)

## `services.bcg.baseTopicPrefix`

Topic prefix added to all MQTT messages.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/misc/bcg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/bcg.nix)

## `services.bcg.device`

Device name to configure gateway to use.

**Type:** `string`

**Declared in:** [nixos/modules/services/misc/bcg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/bcg.nix)

## `services.bcg.environmentFiles`

File to load as environment file. Environment variables from this file will be interpolated into the config file using envsubst with this syntax: `$ENVIRONMENT` or `${VARIABLE}`. This is useful to avoid putting secrets into the nix store.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "/run/keys/bcg.env"
]
```

**Declared in:** [nixos/modules/services/misc/bcg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/bcg.nix)

## `services.bcg.mqtt.cafile`

Certificate Authority file for MQTT server access.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/bcg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/bcg.nix)

## `services.bcg.mqtt.certfile`

Certificate file for MQTT server access.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/bcg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/bcg.nix)

## `services.bcg.mqtt.host`

Host where MQTT server is running.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/misc/bcg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/bcg.nix)

## `services.bcg.mqtt.keyfile`

Key file for MQTT server access.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/bcg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/bcg.nix)

## `services.bcg.mqtt.password`

MQTT server access password.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/bcg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/bcg.nix)

## `services.bcg.mqtt.port`

Port of MQTT server.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
1883
```

**Declared in:** [nixos/modules/services/misc/bcg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/bcg.nix)

## `services.bcg.mqtt.username`

MQTT server access username.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/bcg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/bcg.nix)

## `services.bcg.name`

Name for the device.

Supported variables:

- `{ip}` IP address
- `{id}` The ID of the connected usb-dongle or core-module

`null` can be used for automatic detection from gateway firmware.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/bcg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/bcg.nix)

## `services.bcg.qosNodeMessages`

Set the guarantee of MQTT message delivery.

**Type:** `signed integer`

**Default:**

```nix
1
```

**Declared in:** [nixos/modules/services/misc/bcg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/bcg.nix)

## `services.bcg.rename`

Rename nodes to different name.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/misc/bcg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/bcg.nix)

## `services.bcg.retainNodeMessages`

Specify that node messages should be retaied in MQTT broker.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/bcg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/bcg.nix)

## `services.bcg.verbose`

Verbosity level.

**Type:** `one of "CRITICAL", "ERROR", "WARNING", "INFO", "DEBUG"`

**Default:**

```nix
"WARNING"
```

**Declared in:** [nixos/modules/services/misc/bcg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/bcg.nix)
