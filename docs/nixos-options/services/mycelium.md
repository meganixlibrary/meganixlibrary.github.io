---
title: "services.mycelium"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.mycelium"
license: "MIT"
options: 7
---

# services.mycelium

## `services.mycelium.enable`

Whether to enable mycelium network.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/mycelium.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/mycelium.nix)

## `services.mycelium.package`

The mycelium package to use.

**Type:** `package`

**Default:**

```nix
pkgs.mycelium
```

**Declared in:** [nixos/modules/services/networking/mycelium.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/mycelium.nix)

## `services.mycelium.addHostedPublicNodes`

Adds the hosted peers from <https://github.com/threefoldtech/mycelium#hosted-public-nodes>.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/mycelium.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/mycelium.nix)

## `services.mycelium.extraArgs`

Extra command-line arguments to pass to mycelium.

See `mycelium --help` for all available options.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/mycelium.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/mycelium.nix)

## `services.mycelium.keyFile`

Optional path to a file containing the mycelium key material. If unset, the location `/var/lib/mycelium/key.bin` will be used. If no key exist at this location, it will be generated on startup.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/mycelium.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/mycelium.nix)

## `services.mycelium.openFirewall`

Open the firewall for mycelium

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/mycelium.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/mycelium.nix)

## `services.mycelium.peers`

List of peers to connect to, in the formats:

- `quic://[2001:0db8::1]:9651`
- `quic://192.0.2.1:9651`
- `tcp://[2001:0db8::1]:9651`
- `tcp://192.0.2.1:9651`

If addHostedPublicNodes is set to true, the hosted public nodes will also be added.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/mycelium.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/mycelium.nix)
