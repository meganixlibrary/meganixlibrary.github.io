---
title: "networking.wg-quick"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=networking.wg-quick"
license: "MIT"
options: 24
---

# networking.wg-quick

## `networking.wg-quick.interfaces`

Wireguard interfaces.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  wg0 = {
    address = [
      "192.168.20.4/24"
    ];
    peers = [
      {
        allowedIPs = [
          "192.168.20.1/32"
        ];
        endpoint = "demo.wireguard.io:12913";
        publicKey = "xTIBA5rboUvnH4htodjb6e697QjLERt1NAB4mZqp8Dg=";
      }
    ];
    privateKey = "yAnz5TF+lXXJte14tji3zlMNq+hd2rYUIgJBgB3fBmk=";
  };
}
```

**Declared in:** [nixos/modules/services/networking/wg-quick.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wg-quick.nix)

## `networking.wg-quick.interfaces.<name>.address`

The IP addresses of the interface.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "192.168.2.1/24"
]
```

**Declared in:** [nixos/modules/services/networking/wg-quick.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wg-quick.nix)

## `networking.wg-quick.interfaces.<name>.autostart`

Whether to bring up this interface automatically during boot.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/wg-quick.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wg-quick.nix)

## `networking.wg-quick.interfaces.<name>.configFile`

wg-quick .conf file, describing the interface. Using this option can be a useful means of configuring WireGuard if one has an existing .conf file. This overrides any other configuration interface configuration options. See wg-quick manpage for more details.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"/secret/wg0.conf"
```

**Declared in:** [nixos/modules/services/networking/wg-quick.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wg-quick.nix)

## `networking.wg-quick.interfaces.<name>.dns`

The IP addresses of DNS servers to configure.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "192.168.2.2"
]
```

**Declared in:** [nixos/modules/services/networking/wg-quick.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wg-quick.nix)

## `networking.wg-quick.interfaces.<name>.extraOptions`

Extra options to append to the interface section. Can be used to define AmneziaWG-specific options.

**Type:** `attribute set of (string or signed integer)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  H4 = 12345;
  Jc = 5;
  Jmax = 42;
  Jmin = 10;
  S1 = 60;
  S2 = 90;
}
```

**Declared in:** [nixos/modules/services/networking/wg-quick.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wg-quick.nix)

## `networking.wg-quick.interfaces.<name>.generatePrivateKeyFile`

Automatically generate a private key with `wg genkey`, at the privateKeyFile location.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/wg-quick.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wg-quick.nix)

## `networking.wg-quick.interfaces.<name>.listenPort`

16-bit port for listening. Optional; if not specified, automatically generated based on interface name.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Example:**

```nix
51820
```

**Declared in:** [nixos/modules/services/networking/wg-quick.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wg-quick.nix)

## `networking.wg-quick.interfaces.<name>.mtu`

If not specified, the MTU is automatically determined from the endpoint addresses or the system default route, which is usually a sane choice. However, to manually specify an MTU to override this automatic discovery, this value may be specified explicitly.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Example:**

```nix
1248
```

**Declared in:** [nixos/modules/services/networking/wg-quick.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wg-quick.nix)

## `networking.wg-quick.interfaces.<name>.peers`

Peers linked to the interface.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/wg-quick.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wg-quick.nix)

## `networking.wg-quick.interfaces.<name>.peers.*.allowedIPs`

List of IP (v4 or v6) addresses with CIDR masks from which this peer is allowed to send incoming traffic and to which outgoing traffic for this peer is directed. The catch-all 0.0.0.0/0 may be specified for matching all IPv4 addresses, and ::/0 may be specified for matching all IPv6 addresses.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "10.192.122.3/32"
  "10.192.124.1/24"
]
```

**Declared in:** [nixos/modules/services/networking/wg-quick.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wg-quick.nix)

## `networking.wg-quick.interfaces.<name>.peers.*.endpoint`

Endpoint IP or hostname of the peer, followed by a colon, and then a port number of the peer.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"demo.wireguard.io:12913"
```

**Declared in:** [nixos/modules/services/networking/wg-quick.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wg-quick.nix)

## `networking.wg-quick.interfaces.<name>.peers.*.persistentKeepalive`

This is optional and is by default off, because most users will not need it. It represents, in seconds, between 1 and 65535 inclusive, how often to send an authenticated empty packet to the peer, for the purpose of keeping a stateful firewall or NAT mapping valid persistently. For example, if the interface very rarely sends traffic, but it might at anytime receive traffic from a peer, and it is behind NAT, the interface might benefit from having a persistent keepalive interval of 25 seconds; however, most users will not need this.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Example:**

```nix
25
```

**Declared in:** [nixos/modules/services/networking/wg-quick.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wg-quick.nix)

## `networking.wg-quick.interfaces.<name>.peers.*.presharedKey`

Base64 preshared key generated by `wg genpsk`. Optional, and may be omitted. This option adds an additional layer of symmetric-key cryptography to be mixed into the already existing public-key cryptography, for post-quantum resistance.

Warning: Consider using presharedKeyFile instead if you do not want to store the key in the world-readable Nix store.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"rVXs/Ni9tu3oDBLS4hOyAUAa1qTWVA3loR8eL20os3I="
```

**Declared in:** [nixos/modules/services/networking/wg-quick.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wg-quick.nix)

## `networking.wg-quick.interfaces.<name>.peers.*.presharedKeyFile`

File pointing to preshared key as generated by `wg genpsk`. Optional, and may be omitted. This option adds an additional layer of symmetric-key cryptography to be mixed into the already existing public-key cryptography, for post-quantum resistance.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"/private/wireguard_psk"
```

**Declared in:** [nixos/modules/services/networking/wg-quick.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wg-quick.nix)

## `networking.wg-quick.interfaces.<name>.peers.*.publicKey`

The base64 public key to the peer.

**Type:** `string`

**Example:**

```nix
"xTIBA5rboUvnH4htodjb6e697QjLERt1NAB4mZqp8Dg="
```

**Declared in:** [nixos/modules/services/networking/wg-quick.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wg-quick.nix)

## `networking.wg-quick.interfaces.<name>.postDown`

Command called after the interface is taken down.

**Type:** `strings concatenated with "\n" or (list of string) convertible to it`

**Default:**

```nix
""
```

**Example:**

```nix
"${pkgs.iproute2}/bin/ip netns del foo"
```

**Declared in:** [nixos/modules/services/networking/wg-quick.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wg-quick.nix)

## `networking.wg-quick.interfaces.<name>.postUp`

Commands called after the interface setup.

**Type:** `strings concatenated with "\n" or (list of string) convertible to it`

**Default:**

```nix
""
```

**Example:**

```nix
"${pkgs.iproute2}/bin/ip netns add foo"
```

**Declared in:** [nixos/modules/services/networking/wg-quick.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wg-quick.nix)

## `networking.wg-quick.interfaces.<name>.preDown`

Command called before the interface is taken down.

**Type:** `strings concatenated with "\n" or (list of string) convertible to it`

**Default:**

```nix
""
```

**Example:**

```nix
"${pkgs.iproute2}/bin/ip netns del foo"
```

**Declared in:** [nixos/modules/services/networking/wg-quick.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wg-quick.nix)

## `networking.wg-quick.interfaces.<name>.preUp`

Commands called at the start of the interface setup.

**Type:** `strings concatenated with "\n" or (list of string) convertible to it`

**Default:**

```nix
""
```

**Example:**

```nix
"${pkgs.iproute2}/bin/ip netns add foo"
```

**Declared in:** [nixos/modules/services/networking/wg-quick.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wg-quick.nix)

## `networking.wg-quick.interfaces.<name>.privateKey`

Base64 private key generated by `wg genkey`.

Warning: Consider using privateKeyFile instead if you do not want to store the key in the world-readable Nix store.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"yAnz5TF+lXXJte14tji3zlMNq+hd2rYUIgJBgB3fBmk="
```

**Declared in:** [nixos/modules/services/networking/wg-quick.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wg-quick.nix)

## `networking.wg-quick.interfaces.<name>.privateKeyFile`

Private key file as generated by `wg genkey`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"/private/wireguard_key"
```

**Declared in:** [nixos/modules/services/networking/wg-quick.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wg-quick.nix)

## `networking.wg-quick.interfaces.<name>.table`

The kernel routing table to add this interface's associated routes to. Setting this is useful for e.g. policy routing ("ip rule") or virtual routing and forwarding ("ip vrf"). Both numeric table IDs and table names (/etc/rt_tables) can be used. Defaults to "main".

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"main"
```

**Declared in:** [nixos/modules/services/networking/wg-quick.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wg-quick.nix)

## `networking.wg-quick.interfaces.<name>.type`

The type of the interface. Currently only "wireguard" and "amneziawg" are supported.

**Type:** `one of "wireguard", "amneziawg"`

**Default:**

```nix
"wireguard"
```

**Example:**

```nix
"amneziawg"
```

**Declared in:** [nixos/modules/services/networking/wg-quick.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wg-quick.nix)
