---
title: "services.cjdns"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.cjdns"
license: "MIT"
options: 21
---

# services.cjdns

## `services.cjdns.enable`

Whether to enable the cjdns network encryption and routing engine. A file at /etc/cjdns.keys will be created if it does not exist to contain a random secret key that your IPv6 address will be derived from.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/cjdns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cjdns.nix)

## `services.cjdns.ETHInterface.beacon`

Auto-connect to other cjdns nodes on the same network. Options: 0: Disabled. 1: Accept beacons, this will cause cjdns to accept incoming beacon messages and try connecting to the sender. 2: Accept and send beacons, this will cause cjdns to broadcast messages on the local network which contain a randomly generated per-session password, other nodes which have this set to 1 or 2 will hear the beacon messages and connect automatically.

**Type:** `signed integer`

**Default:**

```nix
2
```

**Declared in:** [nixos/modules/services/networking/cjdns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cjdns.nix)

## `services.cjdns.ETHInterface.bind`

Bind to this device for native ethernet operation. `all` is a pseudo-name which will try to connect to all devices.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"eth0"
```

**Declared in:** [nixos/modules/services/networking/cjdns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cjdns.nix)

## `services.cjdns.ETHInterface.connectTo`

Credentials for connecting look similar to UDP credientials except they begin with the mac address.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "01:02:03:04:05:06" = {
    hostname = "homer.hype";
    password = "5kG15EfpdcKNX3f2GSQ0H1HC7yIfxoCoImnO5FHM";
    publicKey = "371zpkgs8ss387tmr81q04mp0hg1skb51hw34vk1cq644mjqhup0.k";
  };
}
```

**Declared in:** [nixos/modules/services/networking/cjdns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cjdns.nix)

## `services.cjdns.ETHInterface.connectTo.<name>.hostname`

Optional hostname to add to /etc/hosts; prevents reverse lookup failures.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"foobar.hype"
```

**Declared in:** [nixos/modules/services/networking/cjdns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cjdns.nix)

## `services.cjdns.ETHInterface.connectTo.<name>.login`

(optional) name your peer has for you

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/cjdns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cjdns.nix)

## `services.cjdns.ETHInterface.connectTo.<name>.password`

Authorized password to the opposite end of the tunnel.

**Type:** `string`

**Declared in:** [nixos/modules/services/networking/cjdns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cjdns.nix)

## `services.cjdns.ETHInterface.connectTo.<name>.peerName`

(optional) human-readable name for peer

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/cjdns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cjdns.nix)

## `services.cjdns.ETHInterface.connectTo.<name>.publicKey`

Public key at the opposite end of the tunnel.

**Type:** `string`

**Declared in:** [nixos/modules/services/networking/cjdns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cjdns.nix)

## `services.cjdns.UDPInterface.bind`

Address and port to bind UDP tunnels to.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"192.168.1.32:43211"
```

**Declared in:** [nixos/modules/services/networking/cjdns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cjdns.nix)

## `services.cjdns.UDPInterface.connectTo`

Credentials for making UDP tunnels.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "192.168.1.1:27313" = {
    hostname = "homer.hype";
    password = "5kG15EfpdcKNX3f2GSQ0H1HC7yIfxoCoImnO5FHM";
    publicKey = "371zpkgs8ss387tmr81q04mp0hg1skb51hw34vk1cq644mjqhup0.k";
  };
}
```

**Declared in:** [nixos/modules/services/networking/cjdns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cjdns.nix)

## `services.cjdns.UDPInterface.connectTo.<name>.hostname`

Optional hostname to add to /etc/hosts; prevents reverse lookup failures.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"foobar.hype"
```

**Declared in:** [nixos/modules/services/networking/cjdns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cjdns.nix)

## `services.cjdns.UDPInterface.connectTo.<name>.login`

(optional) name your peer has for you

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/cjdns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cjdns.nix)

## `services.cjdns.UDPInterface.connectTo.<name>.password`

Authorized password to the opposite end of the tunnel.

**Type:** `string`

**Declared in:** [nixos/modules/services/networking/cjdns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cjdns.nix)

## `services.cjdns.UDPInterface.connectTo.<name>.peerName`

(optional) human-readable name for peer

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/cjdns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cjdns.nix)

## `services.cjdns.UDPInterface.connectTo.<name>.publicKey`

Public key at the opposite end of the tunnel.

**Type:** `string`

**Declared in:** [nixos/modules/services/networking/cjdns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cjdns.nix)

## `services.cjdns.addExtraHosts`

Whether to add cjdns peers with an associated hostname to `/etc/hosts`. Beware that enabling this incurs heavy eval-time costs.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/cjdns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cjdns.nix)

## `services.cjdns.admin.bind`

Bind the administration port to this address and port.

**Type:** `string`

**Default:**

```nix
"127.0.0.1:11234"
```

**Declared in:** [nixos/modules/services/networking/cjdns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cjdns.nix)

## `services.cjdns.authorizedPasswords`

Any remote cjdns nodes that offer these passwords on connection will be allowed to route through this node.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "snyrfgkqsc98qh1y4s5hbu0j57xw5s0"
  "z9md3t4p45mfrjzdjurxn4wuj0d8swv"
  "49275fut6tmzu354pq70sr5b95qq0vj"
]
```

**Declared in:** [nixos/modules/services/networking/cjdns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cjdns.nix)

## `services.cjdns.confFile`

Ignore all other cjdns options and load configuration from this file.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/etc/cjdroute.conf"
```

**Declared in:** [nixos/modules/services/networking/cjdns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cjdns.nix)

## `services.cjdns.extraConfig`

Extra configuration, given as attrs, that will be merged recursively with the rest of the JSON generated by this module, at the root node.

**Type:** `attribute set`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  router = {
    interface = {
      tunDevice = "tun10";
    };
  };
}
```

**Declared in:** [nixos/modules/services/networking/cjdns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/cjdns.nix)
