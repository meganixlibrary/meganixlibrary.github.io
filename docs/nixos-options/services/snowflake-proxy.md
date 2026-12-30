---
title: "services.snowflake-proxy"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.snowflake-proxy"
license: "MIT"
options: 6
---

# services.snowflake-proxy

## `services.snowflake-proxy.enable`

Whether to enable snowflake-proxy, a system to defeat internet censorship.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/snowflake-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/snowflake-proxy.nix)

## `services.snowflake-proxy.broker`

Broker URL (default "https://snowflake-broker.torproject.net/")

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/snowflake-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/snowflake-proxy.nix)

## `services.snowflake-proxy.capacity`

Limits the amount of maximum concurrent clients allowed.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/snowflake-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/snowflake-proxy.nix)

## `services.snowflake-proxy.extraFlags`

Extra flags to pass to snowflake-proxy

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "-metrics"
]
```

**Declared in:** [nixos/modules/services/networking/snowflake-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/snowflake-proxy.nix)

## `services.snowflake-proxy.relay`

websocket relay URL (default "wss://snowflake.bamsoftware.com/")

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/snowflake-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/snowflake-proxy.nix)

## `services.snowflake-proxy.stun`

STUN broker URL (default "stun:stun.stunprotocol.org:3478")

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/snowflake-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/snowflake-proxy.nix)
