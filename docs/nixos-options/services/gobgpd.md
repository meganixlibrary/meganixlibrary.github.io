---
title: "services.gobgpd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.gobgpd"
license: "MIT"
options: 2
---

# services.gobgpd

## `services.gobgpd.enable`

Whether to enable GoBGP Routing Daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/gobgpd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/gobgpd.nix)

## `services.gobgpd.settings`

GoBGP configuration. Refer to <https://github.com/osrg/gobgp#documentation> for details on supported values.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  global = {
    config = {
      as = 64512;
      router-id = "192.168.255.1";
    };
  };
  neighbors = [
    {
      config = {
        neighbor-address = "10.0.255.1";
        peer-as = 65001;
      };
    }
    {
      config = {
        neighbor-address = "10.0.255.2";
        peer-as = 65002;
      };
    }
  ];
}
```

**Declared in:** [nixos/modules/services/networking/gobgpd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/gobgpd.nix)
