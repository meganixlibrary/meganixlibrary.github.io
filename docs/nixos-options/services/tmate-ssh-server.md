---
title: "services.tmate-ssh-server"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.tmate-ssh-server"
license: "MIT"
options: 7
---

# services.tmate-ssh-server

## `services.tmate-ssh-server.enable`

Whether to enable tmate ssh server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/tmate-ssh-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tmate-ssh-server.nix)

## `services.tmate-ssh-server.package`

The tmate-ssh-server package to use.

**Type:** `package`

**Default:**

```nix
pkgs.tmate-ssh-server
```

**Declared in:** [nixos/modules/services/networking/tmate-ssh-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tmate-ssh-server.nix)

## `services.tmate-ssh-server.advertisedPort`

External port advertised to clients

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Declared in:** [nixos/modules/services/networking/tmate-ssh-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tmate-ssh-server.nix)

## `services.tmate-ssh-server.host`

External host name

**Type:** `string`

**Default:**

```nix
config.networking.domain or config.networking.hostName
```

**Declared in:** [nixos/modules/services/networking/tmate-ssh-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tmate-ssh-server.nix)

## `services.tmate-ssh-server.keysDir`

Directory containing ssh keys, defaulting to auto-generation

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/tmate-ssh-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tmate-ssh-server.nix)

## `services.tmate-ssh-server.openFirewall`

Whether to automatically open the specified ports in the firewall.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/tmate-ssh-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tmate-ssh-server.nix)

## `services.tmate-ssh-server.port`

Listen port for the ssh server

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
2222
```

**Declared in:** [nixos/modules/services/networking/tmate-ssh-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tmate-ssh-server.nix)
