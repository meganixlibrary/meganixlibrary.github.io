---
title: "services.haproxy"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.haproxy"
license: "MIT"
options: 5
---

# services.haproxy

## `services.haproxy.enable`

Whether to enable HAProxy, the reliable, high performance TCP/HTTP load balancer.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/haproxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/haproxy.nix)

## `services.haproxy.package`

The haproxy package to use.

**Type:** `package`

**Default:**

```nix
pkgs.haproxy
```

**Declared in:** [nixos/modules/services/networking/haproxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/haproxy.nix)

## `services.haproxy.config`

Contents of the HAProxy configuration file, `haproxy.conf`.

**Type:** `null or strings concatenated with "\n"`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/haproxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/haproxy.nix)

## `services.haproxy.group`

Group account under which haproxy runs.

**Type:** `string`

**Default:**

```nix
"haproxy"
```

**Declared in:** [nixos/modules/services/networking/haproxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/haproxy.nix)

## `services.haproxy.user`

User account under which haproxy runs.

**Type:** `string`

**Default:**

```nix
"haproxy"
```

**Declared in:** [nixos/modules/services/networking/haproxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/haproxy.nix)
