---
title: "services.fluent-bit"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.fluent-bit"
license: "MIT"
options: 5
---

# services.fluent-bit

## `services.fluent-bit.enable`

Whether to enable Fluent Bit.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/fluent-bit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/fluent-bit.nix)

## `services.fluent-bit.package`

The fluent-bit package to use.

**Type:** `package`

**Default:**

```nix
pkgs.fluent-bit
```

**Declared in:** [nixos/modules/services/monitoring/fluent-bit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/fluent-bit.nix)

## `services.fluent-bit.configurationFile`

Fluent Bit configuration. See <https://docs.fluentbit.io/manual/administration/configuring-fluent-bit/yaml> for supported values.

`configurationFile` takes precedence over `settings`.

Note: Restricted evaluation blocks access to paths outside the Nix store. This means detecting content changes for mutable paths (i.e. not input or content-addressed) can't be done. As a result, `nixos-rebuild` won't reload/restart the systemd unit when mutable path contents change. `systemctl restart fluent-bit.service` must be used instead.

**Type:** `absolute path`

**Default:**

```nix
yamlFormat.generate "fluent-bit.yaml" cfg.settings
```

**Example:**

```nix
"/etc/fluent-bit/fluent-bit.yaml"
```

**Declared in:** [nixos/modules/services/monitoring/fluent-bit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/fluent-bit.nix)

## `services.fluent-bit.graceLimit`

The grace time limit. Sets the systemd unit's `TimeoutStopSec`.

The `service.grace` option in the Fluent Bit configuration should be ≤ this option.

**Type:** `null or positive integer, meaning >0, or string`

**Default:**

```nix
null
```

**Example:**

```nix
30
```

**Declared in:** [nixos/modules/services/monitoring/fluent-bit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/fluent-bit.nix)

## `services.fluent-bit.settings`

See `configurationFile`.

`configurationFile` takes precedence over `settings`.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  pipeline = {
    inputs = [
      {
        name = "systemd";
        systemd_filter = "_SYSTEMD_UNIT=fluent-bit.service";
      }
    ];
    outputs = [
      {
        file = "fluent-bit.out";
        name = "file";
        path = "/var/log/fluent-bit";
      }
    ];
  };
  service = {
    grace = 30;
  };
}
```

**Declared in:** [nixos/modules/services/monitoring/fluent-bit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/fluent-bit.nix)
