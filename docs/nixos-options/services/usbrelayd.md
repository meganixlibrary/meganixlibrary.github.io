---
title: "services.usbrelayd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.usbrelayd"
license: "MIT"
options: 3
---

# services.usbrelayd

## `services.usbrelayd.enable`

Whether to enable USB Relay MQTT daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/usbrelayd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/usbrelayd.nix)

## `services.usbrelayd.broker`

Hostname or IP address of your MQTT Broker.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Example:**

```nix
[
  "mqtt"
  "192.168.1.1"
]
```

**Declared in:** [nixos/modules/services/hardware/usbrelayd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/usbrelayd.nix)

## `services.usbrelayd.clientName`

Name, your client connects as.

**Type:** `string`

**Default:**

```nix
"MyUSBRelay"
```

**Declared in:** [nixos/modules/services/hardware/usbrelayd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/usbrelayd.nix)
