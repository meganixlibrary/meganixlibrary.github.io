---
title: "services.bird-lg"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.bird-lg"
license: "MIT"
options: 29
---

# services.bird-lg

## `services.bird-lg.package`

The bird-lg package to use.

**Type:** `package`

**Default:**

```nix
pkgs.bird-lg
```

**Declared in:** [nixos/modules/services/networking/bird-lg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/bird-lg.nix)

## `services.bird-lg.frontend.enable`

Whether to enable Bird Looking Glass Frontend Webserver.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/bird-lg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/bird-lg.nix)

## `services.bird-lg.frontend.bgpMapInfo`

Information displayed in bgpmap.

**Type:** `list of string`

**Default:**

```nix
[
  "asn"
  "as-name"
  "ASName"
  "descr"
]
```

**Declared in:** [nixos/modules/services/networking/bird-lg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/bird-lg.nix)

## `services.bird-lg.frontend.dnsInterface`

DNS zone to query ASN information.

**Type:** `string`

**Default:**

```nix
"asn.cymru.com"
```

**Declared in:** [nixos/modules/services/networking/bird-lg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/bird-lg.nix)

## `services.bird-lg.frontend.domain`

Server name domain suffixes.

**Type:** `string`

**Example:**

```nix
"dn42.lantian.pub"
```

**Declared in:** [nixos/modules/services/networking/bird-lg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/bird-lg.nix)

## `services.bird-lg.frontend.extraArgs`

Extra parameters documented [here](https://github.com/xddxdd/bird-lg-go#frontend).

> **Note:** Passing lines (plain strings) is deprecated in favour of passing lists of strings.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/bird-lg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/bird-lg.nix)

## `services.bird-lg.frontend.listenAddresses`

Address to listen on.

**Type:** `string or list of string`

**Default:**

```nix
"127.0.0.1:5000"
```

**Declared in:** [nixos/modules/services/networking/bird-lg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/bird-lg.nix)

## `services.bird-lg.frontend.nameFilter`

Protocol names to hide in summary tables (RE2 syntax),

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"^ospf"
```

**Declared in:** [nixos/modules/services/networking/bird-lg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/bird-lg.nix)

## `services.bird-lg.frontend.navbar.allServers`

Text of 'All server' button in the navigation bar.

**Type:** `string`

**Default:**

```nix
"ALL Servers"
```

**Declared in:** [nixos/modules/services/networking/bird-lg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/bird-lg.nix)

## `services.bird-lg.frontend.navbar.allServersURL`

URL of 'All servers' button.

**Type:** `string`

**Default:**

```nix
"all"
```

**Declared in:** [nixos/modules/services/networking/bird-lg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/bird-lg.nix)

## `services.bird-lg.frontend.navbar.brand`

Brand to show in the navigation bar .

**Type:** `string`

**Default:**

```nix
"Bird-lg Go"
```

**Declared in:** [nixos/modules/services/networking/bird-lg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/bird-lg.nix)

## `services.bird-lg.frontend.navbar.brandURL`

URL of the brand to show in the navigation bar.

**Type:** `string`

**Default:**

```nix
"/"
```

**Declared in:** [nixos/modules/services/networking/bird-lg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/bird-lg.nix)

## `services.bird-lg.frontend.netSpecificMode`

Apply network-specific changes for some networks.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"dn42"
```

**Declared in:** [nixos/modules/services/networking/bird-lg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/bird-lg.nix)

## `services.bird-lg.frontend.protocolFilter`

Information displayed in bgpmap.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "ospf"
]
```

**Declared in:** [nixos/modules/services/networking/bird-lg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/bird-lg.nix)

## `services.bird-lg.frontend.proxyPort`

Port bird-lg-proxy is running on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8000
```

**Declared in:** [nixos/modules/services/networking/bird-lg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/bird-lg.nix)

## `services.bird-lg.frontend.servers`

Server name prefixes.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "gigsgigscloud"
  "hostdare"
]
```

**Declared in:** [nixos/modules/services/networking/bird-lg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/bird-lg.nix)

## `services.bird-lg.frontend.timeout`

Time before request timed out, in seconds.

**Type:** `signed integer`

**Default:**

```nix
120
```

**Declared in:** [nixos/modules/services/networking/bird-lg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/bird-lg.nix)

## `services.bird-lg.frontend.titleBrand`

Prefix of page titles in browser tabs.

**Type:** `string`

**Default:**

```nix
"Bird-lg Go"
```

**Declared in:** [nixos/modules/services/networking/bird-lg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/bird-lg.nix)

## `services.bird-lg.frontend.whois`

Whois server for queries.

**Type:** `string`

**Default:**

```nix
"whois.verisign-grs.com"
```

**Declared in:** [nixos/modules/services/networking/bird-lg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/bird-lg.nix)

## `services.bird-lg.group`

Group to run the service.

**Type:** `string`

**Default:**

```nix
"bird-lg"
```

**Declared in:** [nixos/modules/services/networking/bird-lg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/bird-lg.nix)

## `services.bird-lg.proxy.enable`

Whether to enable Bird Looking Glass Proxy.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/bird-lg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/bird-lg.nix)

## `services.bird-lg.proxy.allowedIPs`

List of IPs or networks to allow (default all allowed).

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "192.168.25.52"
  "192.168.25.53"
  "192.168.0.0/24"
]
```

**Declared in:** [nixos/modules/services/networking/bird-lg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/bird-lg.nix)

## `services.bird-lg.proxy.birdSocket`

Bird control socket path.

**Type:** `string`

**Default:**

```nix
"/var/run/bird/bird.ctl"
```

**Declared in:** [nixos/modules/services/networking/bird-lg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/bird-lg.nix)

## `services.bird-lg.proxy.extraArgs`

Extra parameters documented [here](https://github.com/xddxdd/bird-lg-go#proxy).

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/bird-lg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/bird-lg.nix)

## `services.bird-lg.proxy.listenAddresses`

Address to listen on.

**Type:** `string or list of string`

**Default:**

```nix
"127.0.0.1:8000"
```

**Declared in:** [nixos/modules/services/networking/bird-lg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/bird-lg.nix)

## `services.bird-lg.proxy.traceroute.binary`

Traceroute's binary path.

**Type:** `string`

**Default:**

```nix
"${pkgs.traceroute}/bin/traceroute"
```

**Declared in:** [nixos/modules/services/networking/bird-lg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/bird-lg.nix)

## `services.bird-lg.proxy.traceroute.flags`

Flags for traceroute process

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/bird-lg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/bird-lg.nix)

## `services.bird-lg.proxy.traceroute.rawOutput`

Display traceroute output in raw format.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/bird-lg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/bird-lg.nix)

## `services.bird-lg.user`

User to run the service.

**Type:** `string`

**Default:**

```nix
"bird-lg"
```

**Declared in:** [nixos/modules/services/networking/bird-lg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/bird-lg.nix)
