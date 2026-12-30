---
title: "services.zigbee2mqtt"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.zigbee2mqtt"
license: "MIT"
options: 4
---

# services.zigbee2mqtt

## `services.zigbee2mqtt.enable`

Whether to enable zigbee2mqtt service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/home-automation/zigbee2mqtt.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/zigbee2mqtt.nix)

## `services.zigbee2mqtt.package`

The zigbee2mqtt package to use.

**Type:** `package`

**Default:**

```nix
pkgs.zigbee2mqtt
```

**Declared in:** [nixos/modules/services/home-automation/zigbee2mqtt.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/zigbee2mqtt.nix)

## `services.zigbee2mqtt.dataDir`

Zigbee2mqtt data directory

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/zigbee2mqtt"
```

**Declared in:** [nixos/modules/services/home-automation/zigbee2mqtt.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/zigbee2mqtt.nix)

## `services.zigbee2mqtt.settings`

Your `configuration.yaml` as a Nix attribute set. Check the [documentation](https://www.zigbee2mqtt.io/information/configuration.html) for possible options.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  homeassistant.enabled = config.services.home-assistant.enable;
  permit_join = true;
  serial = {
    port = "/dev/ttyACM1";
  };
}
```

**Declared in:** [nixos/modules/services/home-automation/zigbee2mqtt.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/zigbee2mqtt.nix)
