---
title: "services.xmrig"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.xmrig"
license: "MIT"
options: 3
---

# services.xmrig

## `services.xmrig.enable`

Whether to enable XMRig Mining Software.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/xmrig.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/xmrig.nix)

## `services.xmrig.package`

The xmrig package to use.

**Type:** `package`

**Default:**

```nix
pkgs.xmrig
```

**Example:**

```nix
xmrig-mo
```

**Declared in:** [nixos/modules/services/misc/xmrig.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/xmrig.nix)

## `services.xmrig.settings`

XMRig configuration. Refer to <https://xmrig.com/docs/miner/config> for details on supported values.

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  autosave = true;
  cpu = true;
  opencl = false;
  cuda = false;
  pools = [
    {
      url = "pool.supportxmr.com:443";
      user = "your-wallet";
      keepalive = true;
      tls = true;
    }
  ]
}
```

**Declared in:** [nixos/modules/services/misc/xmrig.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/xmrig.nix)
