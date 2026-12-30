---
title: "services.owncast"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.owncast"
license: "MIT"
options: 8
---

# services.owncast

## `services.owncast.enable`

Whether to enable owncast, a video live streaming solution.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/owncast.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/owncast.nix)

## `services.owncast.dataDir`

The directory where owncast stores its data files. If left as the default value this directory will automatically be created before the owncast server starts, otherwise the sysadmin is responsible for ensuring the directory exists with appropriate ownership and permissions.

**Type:** `string`

**Default:**

```nix
"/var/lib/owncast"
```

**Declared in:** [nixos/modules/services/misc/owncast.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/owncast.nix)

## `services.owncast.group`

Group under which owncast runs.

**Type:** `string`

**Default:**

```nix
"owncast"
```

**Declared in:** [nixos/modules/services/misc/owncast.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/owncast.nix)

## `services.owncast.listen`

The IP address to bind the owncast web server to.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Example:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/misc/owncast.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/owncast.nix)

## `services.owncast.openFirewall`

Open the appropriate ports in the firewall for owncast.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/owncast.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/owncast.nix)

## `services.owncast.port`

TCP port where owncast web-gui listens.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8080
```

**Declared in:** [nixos/modules/services/misc/owncast.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/owncast.nix)

## `services.owncast.rtmp-port`

TCP port where owncast rtmp service listens.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
1935
```

**Declared in:** [nixos/modules/services/misc/owncast.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/owncast.nix)

## `services.owncast.user`

User account under which owncast runs.

**Type:** `string`

**Default:**

```nix
"owncast"
```

**Declared in:** [nixos/modules/services/misc/owncast.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/owncast.nix)
