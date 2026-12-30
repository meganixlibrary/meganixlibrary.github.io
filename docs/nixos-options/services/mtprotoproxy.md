---
title: "services.mtprotoproxy"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.mtprotoproxy"
license: "MIT"
options: 6
---

# services.mtprotoproxy

## `services.mtprotoproxy.enable`

Whether to enable mtprotoproxy.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/mtprotoproxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/mtprotoproxy.nix)

## `services.mtprotoproxy.settings`

Python variables to set for the service.

Refer to <https://github.com/alexbers/mtprotoproxy/blob/master/config.py> for a example config.

**Type:** `open submodule of attribute set of (Python value)`

**Declared in:** [nixos/modules/services/networking/mtprotoproxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/mtprotoproxy.nix)

## `services.mtprotoproxy.settings.AD_TAG`

Tag for advertising that can be obtained from @MTProxybot.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"3c09c680b76ee91a4c25ad51f742267d"
```

**Declared in:** [nixos/modules/services/networking/mtprotoproxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/mtprotoproxy.nix)

## `services.mtprotoproxy.settings.PORT`

TCP port to accept mtproto connections on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
3256
```

**Declared in:** [nixos/modules/services/networking/mtprotoproxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/mtprotoproxy.nix)

## `services.mtprotoproxy.settings.SECURE_ONLY`

Don't allow users to connect in non-secure mode (without random padding).

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/mtprotoproxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/mtprotoproxy.nix)

## `services.mtprotoproxy.settings.USERS`

Allowed users and their secrets. A secret is a 32 characters long hex string.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  tg = "00000000000000000000000000000000";
  tg2 = "0123456789abcdef0123456789abcdef";
}
```

**Declared in:** [nixos/modules/services/networking/mtprotoproxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/mtprotoproxy.nix)
