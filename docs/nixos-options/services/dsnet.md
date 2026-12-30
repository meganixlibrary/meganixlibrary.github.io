---
title: "services.dsnet"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.dsnet"
license: "MIT"
options: 11
---

# services.dsnet

## `services.dsnet.enable`

Whether to enable dsnet, a centralised Wireguard VPN manager.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/dsnet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/dsnet.nix)

## `services.dsnet.package`

The dsnet package to use.

**Type:** `package`

**Default:**

```nix
pkgs.dsnet
```

**Declared in:** [nixos/modules/services/networking/dsnet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/dsnet.nix)

## `services.dsnet.settings`

The settings to use for dsnet. This will be converted to a JSON object that will be passed to dsnet as a patch, using the patch command when the service is started. See the dsnet documentation for more information on the additional options.

Note that the resulting /etc/dsnetconfg.json is more of a database than it is a configuration file. It is therefore recommended that system specific values are configured here, rather than the full configuration including peers.

Peers may be managed via the dsnet add/remove commands, negating the need to manage key material and cumbersom configuration with nix. If you want peer configuration in nix, you may as well use the regular wireguard module.

**Type:** `open submodule of (JSON value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  DNS = "8.8.8.8";
  ExternalHostname = "vpn.example.com";
  ExternalIP = "127.0.0.1";
  ExternalIP6 = "";
  IP = "10.3.148.1";
  IP6 = "";
  ListenPort = 51820;
  Network = "10.3.148.0/22";
  Network6 = "";
  Networks = [
    "0.0.0.0/0"
  ];
}
```

**Declared in:** [nixos/modules/services/networking/dsnet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/dsnet.nix)

## `services.dsnet.settings.ExternalHostname`

The hostname that clients should use to connect to this server. This is used to generate the client configuration files.

This is preferred over ExternalIP, as it allows for IPv4 and IPv6, as well as enabling the ability tp change IP.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"vpn.example.com"
```

**Declared in:** [nixos/modules/services/networking/dsnet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/dsnet.nix)

## `services.dsnet.settings.ExternalIP`

The external IP address of the server. This is used to generate the client configuration files for when an ExternalHostname is not set.

Leaving this empty will cause dsnet to use the IP address of what looks like the WAN interface.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"192.0.2.1"
```

**Declared in:** [nixos/modules/services/networking/dsnet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/dsnet.nix)

## `services.dsnet.settings.ExternalIP6`

The external IPv6 address of the server. This is used to generate the client configuration files for when an ExternalHostname is not set. Used in preference to ExternalIP.

Leaving this empty will cause dsnet to use the IP address of what looks like the WAN interface.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"2001:db8::1"
```

**Declared in:** [nixos/modules/services/networking/dsnet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/dsnet.nix)

## `services.dsnet.settings.IP`

The IPv4 address that the server will use on the network. Leave this empty to let dsnet choose an address.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"172.18.0.1"
```

**Declared in:** [nixos/modules/services/networking/dsnet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/dsnet.nix)

## `services.dsnet.settings.IP6`

The IPv6 address that the server will use on the network Leave this empty to let dsnet choose an address.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"2001:db8::1"
```

**Declared in:** [nixos/modules/services/networking/dsnet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/dsnet.nix)

## `services.dsnet.settings.Network`

The IPv4 network that the server will use to allocate IPs on the network. Leave this empty to let dsnet choose a network.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"172.18.0.0/24"
```

**Declared in:** [nixos/modules/services/networking/dsnet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/dsnet.nix)

## `services.dsnet.settings.Network6`

The IPv6 network that the server will use to allocate IPs on the network. Leave this empty to let dsnet choose a network.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"2001:db8::1/64"
```

**Declared in:** [nixos/modules/services/networking/dsnet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/dsnet.nix)

## `services.dsnet.settings.Networks`

The CIDR networks that should route through this server. Clients will be configured to route traffic for these networks through the server peer.

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Example:**

```nix
[
  "0.0.0.0/0"
  "192.168.0.0/24"
]
```

**Declared in:** [nixos/modules/services/networking/dsnet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/dsnet.nix)
