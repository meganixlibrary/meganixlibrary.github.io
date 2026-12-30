---
title: "networking.wireguard"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=networking.wireguard"
license: "MIT"
options: 32
---

# networking.wireguard

## `networking.wireguard.enable`

Whether to enable WireGuard.

> **Note:** By default, this module is powered by a script-based backend. You can enable the networkd backend with [`networking.wireguard.useNetworkd`](#networkingwireguardusenetworkd).

**Type:** `boolean`

**Default:**

```nix
config.networking.wireguard.interfaces != { }
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/wireguard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wireguard.nix)

## `networking.wireguard.interfaces`

WireGuard interfaces.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  wg0 = {
    ips = [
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

**Declared in:** [nixos/modules/services/networking/wireguard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wireguard.nix)

## `networking.wireguard.interfaces.<name>.allowedIPsAsRoutes`

Determines whether to add allowed IPs as routes or not.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/wireguard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wireguard.nix)

## `networking.wireguard.interfaces.<name>.dynamicEndpointRefreshSeconds`

Periodically refresh the endpoint hostname or address for all peers. Allows WireGuard to notice DNS and IPv4/IPv6 connectivity changes. This option can be set or overridden for individual peers.

Setting this to `0` disables periodic refresh.

**Type:** `signed integer`

**Default:**

```nix
0
```

**Example:**

```nix
300
```

**Declared in:** [nixos/modules/services/networking/wireguard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wireguard.nix)

## `networking.wireguard.interfaces.<name>.extraOptions`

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

**Declared in:** [nixos/modules/services/networking/wireguard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wireguard.nix)

## `networking.wireguard.interfaces.<name>.fwMark`

Mark all wireguard packets originating from this interface with the given firewall mark. The firewall mark can be used in firewalls or policy routing to filter the wireguard packets. This can be useful for setup where all traffic goes through the wireguard tunnel, because the wireguard packets need to be routed differently.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"0x6e6978"
```

**Declared in:** [nixos/modules/services/networking/wireguard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wireguard.nix)

## `networking.wireguard.interfaces.<name>.generatePrivateKeyFile`

Automatically generate a private key with `wg genkey`, at the privateKeyFile location.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/wireguard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wireguard.nix)

## `networking.wireguard.interfaces.<name>.interfaceNamespace`

The pre-existing network namespace the WireGuard interface is moved to. The special value `init` means the init namespace. When `null`, the interface is not moved. See [documentation](https://www.wireguard.com/netns/).

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"init"
```

**Declared in:** [nixos/modules/services/networking/wireguard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wireguard.nix)

## `networking.wireguard.interfaces.<name>.ips`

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

**Declared in:** [nixos/modules/services/networking/wireguard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wireguard.nix)

## `networking.wireguard.interfaces.<name>.listenPort`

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

**Declared in:** [nixos/modules/services/networking/wireguard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wireguard.nix)

## `networking.wireguard.interfaces.<name>.metric`

Set the metric of routes related to this Wireguard interface.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Example:**

```nix
700
```

**Declared in:** [nixos/modules/services/networking/wireguard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wireguard.nix)

## `networking.wireguard.interfaces.<name>.mtu`

Set the maximum transmission unit in bytes for the wireguard interface. Beware that the wireguard packets have a header that may add up to 80 bytes to the mtu. By default, the MTU is (1500 - 80) = 1420. However, if the MTU of the upstream network is lower, the MTU of the wireguard network has to be adjusted as well.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Example:**

```nix
1280
```

**Declared in:** [nixos/modules/services/networking/wireguard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wireguard.nix)

## `networking.wireguard.interfaces.<name>.peers`

Peers linked to the interface.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/wireguard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wireguard.nix)

## `networking.wireguard.interfaces.<name>.peers.*.allowedIPs`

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

**Declared in:** [nixos/modules/services/networking/wireguard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wireguard.nix)

## `networking.wireguard.interfaces.<name>.peers.*.dynamicEndpointRefreshRestartSeconds`

When the dynamic endpoint refresh that is configured via dynamicEndpointRefreshSeconds exits (likely due to a failure), restart that service after this many seconds.

If set to `null` the value of `networking.wireguard.dynamicEndpointRefreshSeconds` will be used as the default.

**Type:** `null or (unsigned integer, meaning >=0)`

**Default:**

```nix
null
```

**Example:**

```nix
5
```

**Declared in:** [nixos/modules/services/networking/wireguard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wireguard.nix)

## `networking.wireguard.interfaces.<name>.peers.*.dynamicEndpointRefreshSeconds`

Periodically re-execute the `wg` utility every this many seconds in order to let WireGuard notice DNS / hostname changes.

Setting this to `0` disables periodic reexecution.

> **Note:** This peer-level setting is not available when [`networking.wireguard.useNetworkd`](#networkingwireguardusenetworkd) is enabled. The interface-level setting may be used instead.

**Type:** `null or signed integer`

**Default:**

```nix
config.networking.wireguard.interfaces.<name>.dynamicEndpointRefreshSeconds
```

**Example:**

```nix
5
```

**Declared in:** [nixos/modules/services/networking/wireguard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wireguard.nix)

## `networking.wireguard.interfaces.<name>.peers.*.endpoint`

Endpoint IP or hostname of the peer, followed by a colon, and then a port number of the peer.

Warning for endpoints with changing IPs: The WireGuard kernel side cannot perform DNS resolution. Thus DNS resolution is done once by the `wg` userspace utility, when setting up WireGuard. Consequently, if the IP address behind the name changes, WireGuard will not notice. This is especially common for dynamic-DNS setups, but also applies to any other DNS-based setup. If you do not use IP endpoints, you likely want to set `networking.wireguard.dynamicEndpointRefreshSeconds` to refresh the IPs periodically.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"demo.wireguard.io:12913"
```

**Declared in:** [nixos/modules/services/networking/wireguard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wireguard.nix)

## `networking.wireguard.interfaces.<name>.peers.*.name`

Name used to derive peer unit name.

**Type:** `string`

**Default:**

```nix
publicKey
```

**Example:**

```nix
"bernd"
```

**Declared in:** [nixos/modules/services/networking/wireguard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wireguard.nix)

## `networking.wireguard.interfaces.<name>.peers.*.persistentKeepalive`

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

**Declared in:** [nixos/modules/services/networking/wireguard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wireguard.nix)

## `networking.wireguard.interfaces.<name>.peers.*.presharedKey`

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

**Declared in:** [nixos/modules/services/networking/wireguard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wireguard.nix)

## `networking.wireguard.interfaces.<name>.peers.*.presharedKeyFile`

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

**Declared in:** [nixos/modules/services/networking/wireguard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wireguard.nix)

## `networking.wireguard.interfaces.<name>.peers.*.publicKey`

The base64 public key of the peer.

**Type:** `(optionally newline-terminated) single-line string`

**Example:**

```nix
"xTIBA5rboUvnH4htodjb6e697QjLERt1NAB4mZqp8Dg="
```

**Declared in:** [nixos/modules/services/networking/wireguard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wireguard.nix)

## `networking.wireguard.interfaces.<name>.postSetup`

Commands called at the end of the interface setup.

**Type:** `strings concatenated with "\n" or (list of string) convertible to it`

**Default:**

```nix
""
```

**Example:**

```nix
''printf "nameserver 10.200.100.1" | ${pkgs.openresolv}/bin/resolvconf -a wg0 -m 0''
```

**Declared in:** [nixos/modules/services/networking/wireguard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wireguard.nix)

## `networking.wireguard.interfaces.<name>.postShutdown`

Commands called after shutting down the interface.

**Type:** `strings concatenated with "\n" or (list of string) convertible to it`

**Default:**

```nix
""
```

**Example:**

```nix
"${pkgs.openresolv}/bin/resolvconf -d wg0"
```

**Declared in:** [nixos/modules/services/networking/wireguard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wireguard.nix)

## `networking.wireguard.interfaces.<name>.preSetup`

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

**Declared in:** [nixos/modules/services/networking/wireguard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wireguard.nix)

## `networking.wireguard.interfaces.<name>.preShutdown`

Commands called before shutting down the interface.

**Type:** `strings concatenated with "\n" or (list of string) convertible to it`

**Default:**

```nix
""
```

**Example:**

```nix
"${pkgs.iproute2}/bin/ip netns del foo"
```

**Declared in:** [nixos/modules/services/networking/wireguard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wireguard.nix)

## `networking.wireguard.interfaces.<name>.privateKey`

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

**Declared in:** [nixos/modules/services/networking/wireguard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wireguard.nix)

## `networking.wireguard.interfaces.<name>.privateKeyFile`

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

**Declared in:** [nixos/modules/services/networking/wireguard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wireguard.nix)

## `networking.wireguard.interfaces.<name>.socketNamespace`

The pre-existing network namespace in which the WireGuard interface is created, and which retains the socket even if the interface is moved via `interfaceNamespace`. When `null`, the interface is created in the init namespace. See [documentation](https://www.wireguard.com/netns/).

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"container"
```

**Declared in:** [nixos/modules/services/networking/wireguard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wireguard.nix)

## `networking.wireguard.interfaces.<name>.table`

The kernel routing table to add this interface's associated routes to. Setting this is useful for e.g. policy routing ("ip rule") or virtual routing and forwarding ("ip vrf"). Both numeric table IDs and table names (/etc/rt_tables) can be used. Defaults to "main".

**Type:** `string`

**Default:**

```nix
"main"
```

**Declared in:** [nixos/modules/services/networking/wireguard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wireguard.nix)

## `networking.wireguard.interfaces.<name>.type`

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

**Declared in:** [nixos/modules/services/networking/wireguard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wireguard.nix)

## `networking.wireguard.useNetworkd`

Whether to use networkd as the network configuration backend for Wireguard instead of the legacy script-based system.

> **Warning:** Some options have slightly different behavior with the networkd and script-based backends. Check the documentation for each Wireguard option you use before enabling this option.

**Type:** `boolean`

**Default:**

```nix
config.networking.useNetworkd
```

**Declared in:** [nixos/modules/services/networking/wireguard-networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wireguard-networkd.nix)
