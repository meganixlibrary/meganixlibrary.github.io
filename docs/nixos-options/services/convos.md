---
title: "services.convos"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.convos"
license: "MIT"
options: 4
---

# services.convos

## `services.convos.enable`

Whether to enable Convos.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/convos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/convos.nix)

## `services.convos.listenAddress`

Address or host the web interface should listen on

**Type:** `string`

**Default:**

```nix
"*"
```

**Example:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/web-apps/convos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/convos.nix)

## `services.convos.listenPort`

Port the web interface should listen on

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
3000
```

**Example:**

```nix
8080
```

**Declared in:** [nixos/modules/services/web-apps/convos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/convos.nix)

## `services.convos.reverseProxy`

Enables reverse proxy support. This will allow Convos to automatically pick up the `X-Forwarded-For` and `X-Request-Base` HTTP headers set in your reverse proxy web server. Note that enabling this option without a reverse proxy in front will be a security issue.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/convos.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/convos.nix)
