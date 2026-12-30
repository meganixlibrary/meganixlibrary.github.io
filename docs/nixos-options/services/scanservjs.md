---
title: "services.scanservjs"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.scanservjs"
license: "MIT"
options: 9
---

# services.scanservjs

## `services.scanservjs.enable`

Whether to enable scanservjs.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/scanservjs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/scanservjs.nix)

## `services.scanservjs.extraActions`

Actions to add to config.local.js's `actions`.

**Type:** `list of strings concatenated with "\n"`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/hardware/scanservjs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/scanservjs.nix)

## `services.scanservjs.extraConfig`

Extra code to add to config.local.js's `afterConfig`.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/hardware/scanservjs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/scanservjs.nix)

## `services.scanservjs.extraDevicesConfig`

Extra code to add to config.local.js's `afterDevices`.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/hardware/scanservjs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/scanservjs.nix)

## `services.scanservjs.runAfterScan`

Extra code to add to config.local.js's `afterScan`.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/hardware/scanservjs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/scanservjs.nix)

## `services.scanservjs.settings`

Config to set in config.local.js's `afterConfig`.

**Type:** `open submodule of (JSON value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/hardware/scanservjs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/scanservjs.nix)

## `services.scanservjs.settings.host`

The IP to listen on.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/hardware/scanservjs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/scanservjs.nix)

## `services.scanservjs.settings.port`

The port to listen on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8080
```

**Declared in:** [nixos/modules/services/hardware/scanservjs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/scanservjs.nix)

## `services.scanservjs.stateDir`

State directory for scanservjs.

**Type:** `string`

**Default:**

```nix
"/var/lib/scanservjs"
```

**Declared in:** [nixos/modules/services/hardware/scanservjs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/scanservjs.nix)
