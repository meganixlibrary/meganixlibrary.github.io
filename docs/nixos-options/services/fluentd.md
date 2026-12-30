---
title: "services.fluentd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.fluentd"
license: "MIT"
options: 4
---

# services.fluentd

## `services.fluentd.enable`

Whether to enable fluentd, a data/log collector.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/logging/fluentd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/fluentd.nix)

## `services.fluentd.package`

The fluentd package to use.

**Type:** `package`

**Default:**

```nix
pkgs.fluentd
```

**Declared in:** [nixos/modules/services/logging/fluentd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/fluentd.nix)

## `services.fluentd.config`

Fluentd config.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/logging/fluentd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/fluentd.nix)

## `services.fluentd.plugins`

A list of plugin paths to pass into fluentd. It will make plugins defined in ruby files there available in your config.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/logging/fluentd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/fluentd.nix)
