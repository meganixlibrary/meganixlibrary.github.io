---
title: "services.g3proxy"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.g3proxy"
license: "MIT"
options: 3
---

# services.g3proxy

## `services.g3proxy.enable`

Whether to enable g3proxy, a generic purpose forward proxy.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/g3proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/g3proxy.nix)

## `services.g3proxy.package`

The g3proxy package to use.

**Type:** `package`

**Default:**

```nix
pkgs.g3proxy
```

**Declared in:** [nixos/modules/services/networking/g3proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/g3proxy.nix)

## `services.g3proxy.settings`

Settings of g3proxy.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  server = [{
    name = "test";
    escaper = "default";
    type = "socks_proxy";
    listen = {
      address = "[::]:10086";
    };
  }];
}
```

**Declared in:** [nixos/modules/services/networking/g3proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/g3proxy.nix)
