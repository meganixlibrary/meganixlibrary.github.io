---
title: "programs.proxychains"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.proxychains"
license: "MIT"
options: 15
---

# programs.proxychains

## `programs.proxychains.enable`

Whether to enable proxychains configuration.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/proxychains.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/proxychains.nix)

## `programs.proxychains.package`

The proxychains package to use.

**Type:** `package`

**Default:**

```nix
pkgs.proxychains
```

**Example:**

```nix
proxychains-ng
```

**Declared in:** [nixos/modules/programs/proxychains.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/proxychains.nix)

## `programs.proxychains.chain.length`

Chain length for random chain.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/programs/proxychains.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/proxychains.nix)

## `programs.proxychains.chain.type`

`dynamic` - Each connection will be done via chained proxies all proxies chained in the order as they appear in the list at least one proxy must be online to play in chain (dead proxies are skipped) otherwise `EINTR` is returned to the app.

`strict` - Each connection will be done via chained proxies all proxies chained in the order as they appear in the list all proxies must be online to play in chain otherwise `EINTR` is returned to the app.

`random` - Each connection will be done via random proxy (or proxy chain, see [`programs.proxychains.chain.length`](#programsproxychainschainlength)) from the list.

**Type:** `one of "dynamic", "strict", "random"`

**Default:**

```nix
"strict"
```

**Declared in:** [nixos/modules/programs/proxychains.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/proxychains.nix)

## `programs.proxychains.localnet`

By default enable localnet for loopback address ranges.

**Type:** `string`

**Default:**

```nix
"127.0.0.0/255.0.0.0"
```

**Declared in:** [nixos/modules/programs/proxychains.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/proxychains.nix)

## `programs.proxychains.proxies`

Proxies to be used by proxychains.

**Type:** `attribute set of (submodule)`

**Example:**

```nix
{ myproxy =
  { type = "socks4";
    host = "127.0.0.1";
    port = 1337;
  };
}
```

**Declared in:** [nixos/modules/programs/proxychains.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/proxychains.nix)

## `programs.proxychains.proxies.<name>.enable`

Whether to enable this proxy.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/proxychains.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/proxychains.nix)

## `programs.proxychains.proxies.<name>.host`

Proxy host or IP address.

**Type:** `string`

**Declared in:** [nixos/modules/programs/proxychains.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/proxychains.nix)

## `programs.proxychains.proxies.<name>.port`

Proxy port

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Declared in:** [nixos/modules/programs/proxychains.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/proxychains.nix)

## `programs.proxychains.proxies.<name>.type`

Proxy type.

**Type:** `one of "http", "socks4", "socks5"`

**Declared in:** [nixos/modules/programs/proxychains.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/proxychains.nix)

## `programs.proxychains.proxyDNS`

Proxy DNS requests - no leak for DNS data.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/programs/proxychains.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/proxychains.nix)

## `programs.proxychains.quietMode`

Whether to enable Quiet mode (no output from the library).

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/proxychains.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/proxychains.nix)

## `programs.proxychains.remoteDNSSubnet`

Set the class A subnet number to use for the internal remote DNS mapping, uses the reserved 224.x.x.x range by default.

**Type:** `one of 10, 127, 224`

**Default:**

```nix
224
```

**Declared in:** [nixos/modules/programs/proxychains.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/proxychains.nix)

## `programs.proxychains.tcpConnectTimeOut`

Connection time-out in milliseconds.

**Type:** `signed integer`

**Default:**

```nix
8000
```

**Declared in:** [nixos/modules/programs/proxychains.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/proxychains.nix)

## `programs.proxychains.tcpReadTimeOut`

Connection read time-out in milliseconds.

**Type:** `signed integer`

**Default:**

```nix
15000
```

**Declared in:** [nixos/modules/programs/proxychains.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/proxychains.nix)
