---
title: "services.zwave-js-ui"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.zwave-js-ui"
license: "MIT"
options: 4
---

# services.zwave-js-ui

## `services.zwave-js-ui.enable`

Whether to enable zwave-js-ui.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/home-automation/zwave-js-ui.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/zwave-js-ui.nix)

## `services.zwave-js-ui.package`

The zwave-js-ui package to use.

**Type:** `package`

**Default:**

```nix
pkgs.zwave-js-ui
```

**Declared in:** [nixos/modules/services/home-automation/zwave-js-ui.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/zwave-js-ui.nix)

## `services.zwave-js-ui.serialPort`

Serial port for the Z-Wave controller.

Only used to grant permissions to the device; must be additionally configured in the application

**Type:** `absolute path`

**Example:**

```nix
"/dev/serial/by-id/usb-example"
```

**Declared in:** [nixos/modules/services/home-automation/zwave-js-ui.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/zwave-js-ui.nix)

## `services.zwave-js-ui.settings`

Extra environment variables passed to the zwave-js-ui process.

Check <https://zwave-js.github.io/zwave-js-ui/#/guide/env-vars> for possible options

**Type:** `open submodule of attribute set of (null or string or absolute path or package)`

**Example:**

```nix
{
  HOST = "::";
  PORT = "8091";
}
```

**Declared in:** [nixos/modules/services/home-automation/zwave-js-ui.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/zwave-js-ui.nix)
