---
title: "services.broadcast-box"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.broadcast-box"
license: "MIT"
options: 7
---

# services.broadcast-box

## `services.broadcast-box.enable`

Whether to enable Broadcast Box.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/video/broadcast-box.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/broadcast-box.nix)

## `services.broadcast-box.package`

The broadcast-box package to use.

**Type:** `package`

**Default:**

```nix
pkgs.broadcast-box
```

**Declared in:** [nixos/modules/services/video/broadcast-box.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/broadcast-box.nix)

## `services.broadcast-box.openFirewall`

Whether to enable opening WebRTC traffic ports in the firewall. Randomly selected ports will not be opened. .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/video/broadcast-box.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/broadcast-box.nix)

## `services.broadcast-box.settings`

Attribute set of environment variables.

<https://github.com/Glimesh/broadcast-box#environment-variables>

> **Warning:** The status API exposes stream keys so `DISABLE_STATUS` is enabled by default.

**Type:** `open submodule of attribute set of (null or boolean or signed integer or string)`

**Default:**

```nix
{
  DISABLE_STATUS = true;
}
```

**Example:**

```nix
{
  DISABLE_STATUS = true;
  INCLUDE_PUBLIC_IP_IN_NAT_1_TO_1_IP = true;
  UDP_MUX_PORT = 3000;
}
```

**Declared in:** [nixos/modules/services/video/broadcast-box.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/broadcast-box.nix)

## `services.broadcast-box.web.host`

Host address the HTTP server listens on. By default the server listens on all interfaces.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/video/broadcast-box.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/broadcast-box.nix)

## `services.broadcast-box.web.openFirewall`

Whether to enable opening the HTTP server port and, if enabled, the HTTPS redirect server port in the firewall. .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/video/broadcast-box.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/broadcast-box.nix)

## `services.broadcast-box.web.port`

Port the HTTP server listens on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8080
```

**Declared in:** [nixos/modules/services/video/broadcast-box.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/broadcast-box.nix)
