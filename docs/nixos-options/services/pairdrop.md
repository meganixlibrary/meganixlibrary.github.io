---
title: "services.pairdrop"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.pairdrop"
license: "MIT"
options: 5
---

# services.pairdrop

## `services.pairdrop.enable`

Whether to enable pairdrop.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/pairdrop.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/pairdrop.nix)

## `services.pairdrop.package`

The pairdrop package to use.

**Type:** `package`

**Default:**

```nix
pkgs.pairdrop
```

**Declared in:** [nixos/modules/services/web-apps/pairdrop.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/pairdrop.nix)

## `services.pairdrop.environment`

Additional configuration (environment variables) for PairDrop, see <https://github.com/schlagmichdoch/PairDrop/blob/master/docs/host-your-own.md#environment-variables> for supported values.

**Type:** `open submodule of attribute set of (boolean or signed integer or string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  BLUESKY_BUTTON_ACTIVE = false;
  CUSTOM_BUTTON_ACTIVE = false;
  DEBUG_MODE = true;
  DONATION_BUTTON_ACTIVE = false;
  IPV6_LOCALIZE = 4;
  MASTODON_BUTTON_ACTIVE = false;
  PRIVACYPOLICY_BUTTON_ACTIVE = false;
  RATE_LIMIT = 1;
  RTC_CONFIG = "/etc/pairdrop/rtc-config.json";
  SIGNALING_SERVER = "pairdrop.net";
  TWITTER_BUTTON_ACTIVE = false;
  WS_FALLBACK = true;
}
```

**Declared in:** [nixos/modules/services/web-apps/pairdrop.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/pairdrop.nix)

## `services.pairdrop.port`

The port to listen on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
3000
```

**Example:**

```nix
3010
```

**Declared in:** [nixos/modules/services/web-apps/pairdrop.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/pairdrop.nix)

## `services.pairdrop.rtcConfig`

Configuration for STUN/TURN servers. This is converted to JSON and written into a file automatically. If you want to provide a file path instead, set `RTC_CONFIG` in [`services.pairdrop.environment`](#servicespairdropenvironment).

**Type:** `JSON value`

**Default:**

```nix
null
```

**Example:**

```nix
{
  iceServers = [
    {
      urls = "stun:stun.example.com:19302";
    }
  ];
  sdpSemantics = "unified-plan";
}
```

**Declared in:** [nixos/modules/services/web-apps/pairdrop.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/pairdrop.nix)
