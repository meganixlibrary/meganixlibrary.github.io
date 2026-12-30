---
title: "services.deye-dummycloud"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.deye-dummycloud"
license: "MIT"
options: 4
---

# services.deye-dummycloud

## `services.deye-dummycloud.enable`

Whether to enable the deye-dummycloud service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/home-automation/deye-dummycloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/deye-dummycloud.nix)

## `services.deye-dummycloud.mqttBrokerUrl`

MQTT broker URL

**Type:** `string`

**Default:**

```nix
"mqtt://localhost"
```

**Declared in:** [nixos/modules/services/home-automation/deye-dummycloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/deye-dummycloud.nix)

## `services.deye-dummycloud.mqttPassword`

MQTT password

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/home-automation/deye-dummycloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/deye-dummycloud.nix)

## `services.deye-dummycloud.mqttUsername`

MQTT username

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/home-automation/deye-dummycloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/deye-dummycloud.nix)
