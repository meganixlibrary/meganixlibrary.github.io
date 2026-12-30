---
title: "services.websurfx"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.websurfx"
license: "MIT"
options: 6
---

# services.websurfx

## `services.websurfx.enable`

Whether to enable Websurfx, a metasearch engine.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/websurfx.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/websurfx.nix)

## `services.websurfx.package`

The websurfx package to use.

**Type:** `package`

**Default:**

```nix
pkgs.websurfx
```

**Declared in:** [nixos/modules/services/web-apps/websurfx.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/websurfx.nix)

## `services.websurfx.openFirewall`

Whether to enable Whether to open the used port in the firewall.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/websurfx.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/websurfx.nix)

## `services.websurfx.settings`

Configuration options for Websurfx, see [websurfx/config.lua](https://github.com/neon-mmd/websurfx/blob/rolling/websurfx/config.lua) for supported values.

**Type:** `open submodule of attribute set of lua value`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/websurfx.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/websurfx.nix)

## `services.websurfx.settings.binding_ip`

IP address on which the server should be launched

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/web-apps/websurfx.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/websurfx.nix)

## `services.websurfx.settings.port`

Port on which the server should be launched

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
4567
```

**Declared in:** [nixos/modules/services/web-apps/websurfx.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/websurfx.nix)
