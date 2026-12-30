---
title: "services.v2ray"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.v2ray"
license: "MIT"
options: 4
---

# services.v2ray

## `services.v2ray.enable`

Whether to run v2ray server.

Either `configFile` or `config` must be specified.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/v2ray.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/v2ray.nix)

## `services.v2ray.package`

The v2ray package to use.

**Type:** `package`

**Default:**

```nix
pkgs.v2ray
```

**Declared in:** [nixos/modules/services/networking/v2ray.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/v2ray.nix)

## `services.v2ray.config`

The configuration object.

Either `configFile` or `config` must be specified.

See <https://www.v2fly.org/en_US/v5/config/overview.html>.

**Type:** `null or JSON value`

**Default:**

```nix
null
```

**Example:**

```nix
{
  inbounds = [
    {
      listen = "127.0.0.1";
      port = 1080;
      protocol = "http";
    }
  ];
  outbounds = [
    {
      protocol = "freedom";
    }
  ];
}
```

**Declared in:** [nixos/modules/services/networking/v2ray.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/v2ray.nix)

## `services.v2ray.configFile`

The absolute path to the configuration file.

Either `configFile` or `config` must be specified.

See <https://www.v2fly.org/en_US/v5/config/overview.html>.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"/etc/v2ray/config.json"
```

**Declared in:** [nixos/modules/services/networking/v2ray.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/v2ray.nix)
