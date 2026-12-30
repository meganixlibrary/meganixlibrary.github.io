---
title: "services.invidious"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.invidious"
license: "MIT"
options: 19
---

# services.invidious

## `services.invidious.enable`

Whether to enable Invidious.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/invidious.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/invidious.nix)

## `services.invidious.package`

The invidious package to use.

**Type:** `package`

**Default:**

```nix
pkgs.invidious
```

**Declared in:** [nixos/modules/services/web-apps/invidious.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/invidious.nix)

## `services.invidious.address`

The IP address Invidious should bind to.

**Type:** `string`

**Default:**

```nix
if config.services.invidious.nginx.enable then "127.0.0.1" else "0.0.0.0"
```

**Declared in:** [nixos/modules/services/web-apps/invidious.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/invidious.nix)

## `services.invidious.database.createLocally`

Whether to create a local database with PostgreSQL.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/invidious.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/invidious.nix)

## `services.invidious.database.host`

The database host Invidious should use.

If `null`, the local unix socket is used. Otherwise TCP is used.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/invidious.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/invidious.nix)

## `services.invidious.database.passwordFile`

Path to file containing the database password.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/invidious.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/invidious.nix)

## `services.invidious.database.port`

The port of the database Invidious should use.

Defaults to the the default postgresql port.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
config.services.postgresql.settings.port
```

**Declared in:** [nixos/modules/services/web-apps/invidious.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/invidious.nix)

## `services.invidious.domain`

The FQDN Invidious is reachable on.

This is used to configure nginx and for building absolute URLs.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/invidious.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/invidious.nix)

## `services.invidious.extraSettingsFile`

A file including Invidious settings.

It gets merged with the settings specified in [`services.invidious.settings`](#servicesinvidioussettings) and can be used to store secrets like `hmac_key` outside of the nix store.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/invidious.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/invidious.nix)

## `services.invidious.hmacKeyFile`

A path to a file containing the `hmac_key`. If `null`, a key will be generated automatically on first start.

If non-`null`, this option overrides any `hmac_key` specified in [`services.invidious.settings`](#servicesinvidioussettings) or via [`services.invidious.extraSettingsFile`](#servicesinvidiousextrasettingsfile).

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/invidious.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/invidious.nix)

## `services.invidious.http3-ytproxy.enable`

Whether to enable http3-ytproxy for faster loading of images and video playback.

If [`services.invidious.nginx.enable`](#servicesinvidiousnginxenable) is used, nginx will be configured automatically. If not, you need to configure a reverse proxy yourself according to <https://docs.invidious.io/improve-public-instance/#3-speed-up-video-playback-with-http3-ytproxy>.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/invidious.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/invidious.nix)

## `services.invidious.http3-ytproxy.package`

The http3-ytproxy package to use.

**Type:** `package`

**Default:**

```nix
pkgs.http3-ytproxy
```

**Declared in:** [nixos/modules/services/web-apps/invidious.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/invidious.nix)

## `services.invidious.nginx.enable`

Whether to configure nginx as a reverse proxy for Invidious.

It serves it under the domain specified in `services.invidious.settings.domain` with enabled TLS and ACME. Further configuration can be done through `services.nginx.virtualHosts.${config.services.invidious.settings.domain}.*`, which can also be used to disable AMCE and TLS.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/invidious.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/invidious.nix)

## `services.invidious.port`

The port Invidious should listen on.

To allow access from outside, you can use either `services.invidious.nginx` or add `config.services.invidious.port` to [`networking.firewall.allowedTCPPorts`](../networking/firewall.md#networkingfirewallallowedtcpports).

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
3000
```

**Declared in:** [nixos/modules/services/web-apps/invidious.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/invidious.nix)

## `services.invidious.serviceScale`

How many invidious instances to run.

See <https://docs.invidious.io/improve-public-instance/#2-multiple-invidious-processes> for more details on how this is intended to work. All instances beyond the first one have the options `channel_threads` and `feed_threads` set to 0 to avoid conflicts with multiple instances refreshing subscriptions. Instances will be configured to bind to consecutive ports starting with [`services.invidious.port`](#servicesinvidiousport) for the first instance.

**Type:** `signed integer`

**Default:**

```nix
1
```

**Declared in:** [nixos/modules/services/web-apps/invidious.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/invidious.nix)

## `services.invidious.settings`

The settings Invidious should use.

See [config.example.yml](https://github.com/iv-org/invidious/blob/master/config/config.example.yml) for a list of all possible options.

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/invidious.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/invidious.nix)

## `services.invidious.sig-helper.enable`

Whether to enable and configure inv-sig-helper to emulate the youtube client's javascript. This is required to make certain videos playable.

This will download and run completely untrusted javascript from youtube! While this service is sandboxed, this may still be an issue!

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/invidious.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/invidious.nix)

## `services.invidious.sig-helper.package`

The inv-sig-helper package to use.

**Type:** `package`

**Default:**

```nix
pkgs.inv-sig-helper
```

**Declared in:** [nixos/modules/services/web-apps/invidious.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/invidious.nix)

## `services.invidious.sig-helper.listenAddress`

The IP address/port where inv-sig-helper should listen.

**Type:** `string`

**Default:**

```nix
"127.0.0.1:2999"
```

**Declared in:** [nixos/modules/services/web-apps/invidious.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/invidious.nix)
