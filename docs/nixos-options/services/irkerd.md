---
title: "services.irkerd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.irkerd"
license: "MIT"
options: 4
---

# services.irkerd

## `services.irkerd.enable`

Whether to enable irker, an IRC notification daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/irkerd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/irkerd.nix)

## `services.irkerd.listenAddress`

Specifies the bind address on which the irker daemon listens. The default is localhost.

Irker authors strongly warn about the risks of running this on a publicly accessible interface, so change this with caution.

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Example:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/misc/irkerd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/irkerd.nix)

## `services.irkerd.nick`

Nick to use for irker

**Type:** `string`

**Default:**

```nix
"irker"
```

**Declared in:** [nixos/modules/services/misc/irkerd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/irkerd.nix)

## `services.irkerd.openPorts`

Open ports in the firewall for irkerd

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/irkerd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/irkerd.nix)
