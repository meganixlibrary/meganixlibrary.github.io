---
title: "services.tailscaleAuth"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.tailscaleAuth"
license: "MIT"
options: 5
---

# services.tailscaleAuth

## `services.tailscaleAuth.enable`

Whether to enable tailscale.nginx-auth, to authenticate users via tailscale.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/tailscale-auth.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tailscale-auth.nix)

## `services.tailscaleAuth.package`

The tailscale-nginx-auth package to use.

**Type:** `package`

**Default:**

```nix
pkgs.tailscale-nginx-auth
```

**Declared in:** [nixos/modules/services/networking/tailscale-auth.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tailscale-auth.nix)

## `services.tailscaleAuth.group`

Group which runs tailscale-nginx-auth

**Type:** `string`

**Default:**

```nix
"tailscale-nginx-auth"
```

**Declared in:** [nixos/modules/services/networking/tailscale-auth.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tailscale-auth.nix)

## `services.tailscaleAuth.socketPath`

Path of the socket listening to authorization requests.

**Type:** `absolute path`

**Default:**

```nix
"/run/tailscale-nginx-auth/tailscale-nginx-auth.sock"
```

**Declared in:** [nixos/modules/services/networking/tailscale-auth.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tailscale-auth.nix)

## `services.tailscaleAuth.user`

User which runs tailscale-nginx-auth

**Type:** `string`

**Default:**

```nix
"tailscale-nginx-auth"
```

**Declared in:** [nixos/modules/services/networking/tailscale-auth.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tailscale-auth.nix)
