---
title: "services.toxBootstrapd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.toxBootstrapd"
license: "MIT"
options: 4
---

# services.toxBootstrapd

## `services.toxBootstrapd.enable`

Whether to enable the Tox DHT bootstrap daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/tox-bootstrapd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tox-bootstrapd.nix)

## `services.toxBootstrapd.extraConfig`

Configuration for bootstrap daemon. See <https://github.com/irungentoo/toxcore/blob/master/other/bootstrap_daemon/tox-bootstrapd.conf> and <https://wiki.tox.chat/users/nodes>.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/tox-bootstrapd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tox-bootstrapd.nix)

## `services.toxBootstrapd.keysFile`

Node key file.

**Type:** `string`

**Default:**

```nix
"/var/lib/tox-bootstrapd/keys"
```

**Declared in:** [nixos/modules/services/networking/tox-bootstrapd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tox-bootstrapd.nix)

## `services.toxBootstrapd.port`

Listening port (UDP).

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
33445
```

**Declared in:** [nixos/modules/services/networking/tox-bootstrapd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tox-bootstrapd.nix)
