---
title: "services.nntp-proxy"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.nntp-proxy"
license: "MIT"
options: 16
---

# services.nntp-proxy

## `services.nntp-proxy.enable`

Whether to enable NNTP-Proxy.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/nntp-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nntp-proxy.nix)

## `services.nntp-proxy.listenAddress`

Proxy listen address (IPv6 literal addresses need to be enclosed in "\[" and "\]" characters)

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Example:**

```nix
"[::]"
```

**Declared in:** [nixos/modules/services/networking/nntp-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nntp-proxy.nix)

## `services.nntp-proxy.port`

Proxy listen port

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
5555
```

**Declared in:** [nixos/modules/services/networking/nntp-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nntp-proxy.nix)

## `services.nntp-proxy.prohibitPosting`

Whether to prohibit posting to the upstream server

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/nntp-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nntp-proxy.nix)

## `services.nntp-proxy.sslCert`

Proxy ssl certificate path

**Type:** `string`

**Default:**

```nix
"cert.pem"
```

**Example:**

```nix
"/path/to/your/cert.file"
```

**Declared in:** [nixos/modules/services/networking/nntp-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nntp-proxy.nix)

## `services.nntp-proxy.sslKey`

Proxy ssl key path

**Type:** `string`

**Default:**

```nix
"key.pem"
```

**Example:**

```nix
"/path/to/your/key.file"
```

**Declared in:** [nixos/modules/services/networking/nntp-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nntp-proxy.nix)

## `services.nntp-proxy.upstreamMaxConnections`

Upstream server maximum allowed concurrent connections

**Type:** `signed integer`

**Default:**

```nix
20
```

**Declared in:** [nixos/modules/services/networking/nntp-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nntp-proxy.nix)

## `services.nntp-proxy.upstreamPassword`

Upstream server password

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/nntp-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nntp-proxy.nix)

## `services.nntp-proxy.upstreamPort`

Upstream server port

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
563
```

**Declared in:** [nixos/modules/services/networking/nntp-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nntp-proxy.nix)

## `services.nntp-proxy.upstreamServer`

Upstream server address

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"ssl-eu.astraweb.com"
```

**Declared in:** [nixos/modules/services/networking/nntp-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nntp-proxy.nix)

## `services.nntp-proxy.upstreamUser`

Upstream server username

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/nntp-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nntp-proxy.nix)

## `services.nntp-proxy.users`

NNTP-Proxy user configuration

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "user1" = {
    passwordHash = "$6$1l0t5Kn2Dk$appzivc./9l/kjq57eg5UCsBKlcfyCr0zNWYNerKoPsI1d7eAwiT0SVsOVx/CTgaBNT/u4fi2vN.iGlPfv1ek0";
    maxConnections = 5;
  };
  "anotheruser" = {
    passwordHash = "$6$6lwEsWB.TmsS$W7m1riUx4QrA8pKJz8hvff0dnF1NwtZXgdjmGqA1Dx2MDPj07tI9GNcb0SWlMglE.2/hBgynDdAd/XqqtRqVQ0";
    maxConnections = 7;
  };
}
```

**Declared in:** [nixos/modules/services/networking/nntp-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nntp-proxy.nix)

## `services.nntp-proxy.users.<name>.maxConnections`

Maximum number of concurrent connections to the proxy for this user

**Type:** `signed integer`

**Default:**

```nix
1
```

**Declared in:** [nixos/modules/services/networking/nntp-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nntp-proxy.nix)

## `services.nntp-proxy.users.<name>.passwordHash`

SHA-512 password hash (can be generated by `mkpasswd -m sha-512 <password>`)

**Type:** `string`

**Example:**

```nix
"$6$GtzE7FrpE$wwuVgFYU.TZH4Rz.Snjxk9XGua89IeVwPQ/fEUD8eujr40q5Y021yhn0aNcsQ2Ifw.BLclyzvzgegopgKcneL0"
```

**Declared in:** [nixos/modules/services/networking/nntp-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nntp-proxy.nix)

## `services.nntp-proxy.users.<name>.username`

Username

**Type:** `string`

**Declared in:** [nixos/modules/services/networking/nntp-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nntp-proxy.nix)

## `services.nntp-proxy.verbosity`

Verbosity level

**Type:** `one of "error", "warning", "notice", "info", "debug"`

**Default:**

```nix
"info"
```

**Example:**

```nix
"error"
```

**Declared in:** [nixos/modules/services/networking/nntp-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nntp-proxy.nix)
