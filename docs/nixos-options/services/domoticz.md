---
title: "services.domoticz"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.domoticz"
license: "MIT"
options: 3
---

# services.domoticz

## `services.domoticz.enable`

Whether to enable Domoticz home automation.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/domoticz.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/domoticz.nix)

## `services.domoticz.bind`

IP address to bind to.

**Type:** `string`

**Default:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/misc/domoticz.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/domoticz.nix)

## `services.domoticz.port`

Port to bind to for HTTP, set to 0 to disable HTTP.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8080
```

**Declared in:** [nixos/modules/services/misc/domoticz.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/domoticz.nix)
