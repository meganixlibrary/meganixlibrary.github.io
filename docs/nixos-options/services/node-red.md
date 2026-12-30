---
title: "services.node-red"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.node-red"
license: "MIT"
options: 11
---

# services.node-red

## `services.node-red.enable`

Whether to enable the Node-RED service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/node-red.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/node-red.nix)

## `services.node-red.package`

The node-red package to use.

**Type:** `package`

**Default:**

```nix
pkgs.node-red
```

**Declared in:** [nixos/modules/services/web-apps/node-red.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/node-red.nix)

## `services.node-red.configFile`

Path to the JavaScript configuration file. See <https://github.com/node-red/node-red/blob/master/packages/node_modules/node-red/settings.js> for a configuration example.

**Type:** `absolute path`

**Default:**

```nix
"${package}/lib/node_modules/node-red/packages/node_modules/node-red/settings.js"
```

**Declared in:** [nixos/modules/services/web-apps/node-red.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/node-red.nix)

## `services.node-red.define`

List of settings.js overrides to pass via -D to Node-RED.

**Type:** `attribute set`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "logging.console.level" = "trace";
}
```

**Declared in:** [nixos/modules/services/web-apps/node-red.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/node-red.nix)

## `services.node-red.group`

Group under which Node-RED runs.If left as the default value this group will automatically be created on system activation, otherwise the sysadmin is responsible for ensuring the group exists.

**Type:** `string`

**Default:**

```nix
"node-red"
```

**Declared in:** [nixos/modules/services/web-apps/node-red.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/node-red.nix)

## `services.node-red.openFirewall`

Open ports in the firewall for the server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/node-red.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/node-red.nix)

## `services.node-red.port`

Listening port.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
1880
```

**Declared in:** [nixos/modules/services/web-apps/node-red.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/node-red.nix)

## `services.node-red.safe`

Whether to launch Node-RED in --safe mode.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/node-red.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/node-red.nix)

## `services.node-red.user`

User under which Node-RED runs.If left as the default value this user will automatically be created on system activation, otherwise the sysadmin is responsible for ensuring the user exists.

**Type:** `string`

**Default:**

```nix
"node-red"
```

**Declared in:** [nixos/modules/services/web-apps/node-red.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/node-red.nix)

## `services.node-red.userDir`

The directory to store all user data, such as flow and credential files and all library data. If left as the default value this directory will automatically be created before the node-red service starts, otherwise the sysadmin is responsible for ensuring the directory exists with appropriate ownership and permissions.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/node-red"
```

**Declared in:** [nixos/modules/services/web-apps/node-red.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/node-red.nix)

## `services.node-red.withNpmAndGcc`

Give Node-RED access to npm and GCC at runtime, so 'Nodes' can be downloaded and managed imperatively via the 'Palette Manager'.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/node-red.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/node-red.nix)
