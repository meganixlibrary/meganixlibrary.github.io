---
title: "services.xray"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.xray"
license: "MIT"
options: 4
---

# services.xray

## `services.xray.enable`

Whether to run xray server.

Either `settingsFile` or `settings` must be specified.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/xray.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/xray.nix)

## `services.xray.package`

The xray package to use.

**Type:** `package`

**Default:**

```nix
pkgs.xray
```

**Declared in:** [nixos/modules/services/networking/xray.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/xray.nix)

## `services.xray.settings`

The configuration object.

Either `settingsFile` or `settings` must be specified.

See <https://www.v2fly.org/en_US/config/overview.html>.

**Type:** `null or (attribute set of unspecified value)`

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

**Declared in:** [nixos/modules/services/networking/xray.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/xray.nix)

## `services.xray.settingsFile`

The absolute path to the configuration file.

Either `settingsFile` or `settings` must be specified.

See <https://www.v2fly.org/en_US/config/overview.html>.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/etc/xray/config.json"
```

**Declared in:** [nixos/modules/services/networking/xray.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/xray.nix)
