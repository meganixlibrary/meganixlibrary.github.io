---
title: "services.uptime-kuma"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.uptime-kuma"
license: "MIT"
options: 4
---

# services.uptime-kuma

## `services.uptime-kuma.enable`

Whether to enable Uptime Kuma, this assumes a reverse proxy to be set.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/uptime-kuma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/uptime-kuma.nix)

## `services.uptime-kuma.package`

The uptime-kuma package to use.

**Type:** `package`

**Default:**

```nix
pkgs.uptime-kuma
```

**Declared in:** [nixos/modules/services/monitoring/uptime-kuma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/uptime-kuma.nix)

## `services.uptime-kuma.appriseSupport`

Whether to enable apprise support for notifications.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/uptime-kuma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/uptime-kuma.nix)

## `services.uptime-kuma.settings`

Additional configuration for Uptime Kuma, see <https://github.com/louislam/uptime-kuma/wiki/Environment-Variables> for supported values.

**Type:** `open submodule of attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  NODE_EXTRA_CA_CERTS = {
    _type = "literalExpression";
    text = "config.security.pki.caBundle";
  };
  PORT = "4000";
  UPTIME_KUMA_DB_HOSTNAME = "localhost";
  UPTIME_KUMA_DB_NAME = "uptime-kuma";
  UPTIME_KUMA_DB_PASSWORD = "uptime-kuma";
  UPTIME_KUMA_DB_TYPE = "mariadb";
  UPTIME_KUMA_DB_USERNAME = "uptime-kuma";
}
```

**Declared in:** [nixos/modules/services/monitoring/uptime-kuma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/uptime-kuma.nix)
