---
title: "services.easytier"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.easytier"
license: "MIT"
options: 19
---

# services.easytier

## `services.easytier.enable`

Whether to enable EasyTier daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/easytier.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/easytier.nix)

## `services.easytier.package`

The easytier package to use.

**Type:** `package`

**Default:**

```nix
pkgs.easytier
```

**Declared in:** [nixos/modules/services/networking/easytier.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/easytier.nix)

## `services.easytier.allowSystemForward`

Whether to enable Allow the system to forward packets from easytier. Useful when `proxy_forward_by_system` enabled. .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/easytier.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/easytier.nix)

## `services.easytier.instances`

EasyTier instances.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  extraSettings = {
    flags = {
      dev_name = "tun1";
    };
  };
  settings = {
    ipv4 = "10.144.144.1/24";
    network_name = "easytier";
    network_secret = "easytier";
    peers = [
      "tcp://public.easytier.cn:11010"
      "wss://example.com:443"
    ];
  };
}
```

**Declared in:** [nixos/modules/services/networking/easytier.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/easytier.nix)

## `services.easytier.instances.<name>.enable`

Enable the instance.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/easytier.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/easytier.nix)

## `services.easytier.instances.<name>.configFile`

Path to easytier config file. Setting this option will override `settings` and `extraSettings` of this instance.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/easytier.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/easytier.nix)

## `services.easytier.instances.<name>.configServer`

Configure the instance from config server. When this option set, any other settings for configuring the instance manually except `hostname` will be ignored. Valid formats are:

- full uri for custom server: `udp://example.com:22020/<token>`

Since 2.7.0 a full URL is required; a bare `<token>` is rejected.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"udp://example.com:22020/myusername"
```

**Declared in:** [nixos/modules/services/networking/easytier.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/easytier.nix)

## `services.easytier.instances.<name>.environmentFiles`

Environment files for this instance. All command-line args have corresponding environment variables.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  /path/to/.env
  /path/to/.env.secret
]
```

**Declared in:** [nixos/modules/services/networking/easytier.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/easytier.nix)

## `services.easytier.instances.<name>.extraArgs`

Extra args append to the easytier command-line.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/easytier.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/easytier.nix)

## `services.easytier.instances.<name>.extraSettings`

Extra settings to add to `easytier-‹name›.toml`.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/easytier.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/easytier.nix)

## `services.easytier.instances.<name>.settings`

Settings to generate `easytier-‹name›.toml`

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/easytier.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/easytier.nix)

## `services.easytier.instances.<name>.settings.dhcp`

Automatically determine the IPv4 address of this peer based on existing peers on network.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/easytier.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/easytier.nix)

## `services.easytier.instances.<name>.settings.hostname`

Hostname shown in peer list and web console.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/easytier.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/easytier.nix)

## `services.easytier.instances.<name>.settings.instance_name`

Identify different instances on same host

**Type:** `string`

**Default:**

```nix
"‹name›"
```

**Declared in:** [nixos/modules/services/networking/easytier.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/easytier.nix)

## `services.easytier.instances.<name>.settings.ipv4`

IPv4 cidr address of this peer in the virtual network. If empty, this peer will only forward packets and no TUN device will be created.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"10.144.144.1/24"
```

**Declared in:** [nixos/modules/services/networking/easytier.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/easytier.nix)

## `services.easytier.instances.<name>.settings.listeners`

Listener addresses to accept connections from other peers. Valid format is: `<proto>://<addr>:<port>`, where the protocol can be `tcp`, `udp`, `ring`, `wg`, `ws`, `wss`.

**Type:** `list of string`

**Default:**

```nix
[
  "tcp://0.0.0.0:11010"
  "udp://0.0.0.0:11010"
]
```

**Declared in:** [nixos/modules/services/networking/easytier.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/easytier.nix)

## `services.easytier.instances.<name>.settings.network_name`

EasyTier network name.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/easytier.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/easytier.nix)

## `services.easytier.instances.<name>.settings.network_secret`

EasyTier network credential used for verification and encryption. It can also be set in environmentFile.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/easytier.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/easytier.nix)

## `services.easytier.instances.<name>.settings.peers`

Peers to connect initially. Valid format is: `<proto>://<addr>:<port>`.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "tcp://example.com:11010"
]
```

**Declared in:** [nixos/modules/services/networking/easytier.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/easytier.nix)
