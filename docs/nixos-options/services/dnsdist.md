---
title: "services.dnsdist"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.dnsdist"
license: "MIT"
options: 10
---

# services.dnsdist

## `services.dnsdist.enable`

Whether to enable dnsdist domain name server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/dnsdist.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/dnsdist.nix)

## `services.dnsdist.dnscrypt.enable`

Whether to enable a DNSCrypt endpoint to dnsdist.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/dnsdist.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/dnsdist.nix)

## `services.dnsdist.dnscrypt.certLifetime`

The lifetime (in minutes) of the resolver certificate. This will be automatically rotated before expiration.

**Type:** `positive integer, meaning >0`

**Default:**

```nix
15
```

**Declared in:** [nixos/modules/services/networking/dnsdist.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/dnsdist.nix)

## `services.dnsdist.dnscrypt.listenAddress`

Listen IP address of the endpoint

**Type:** `string`

**Default:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/networking/dnsdist.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/dnsdist.nix)

## `services.dnsdist.dnscrypt.listenPort`

Listen port of the endpoint

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
443
```

**Declared in:** [nixos/modules/services/networking/dnsdist.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/dnsdist.nix)

## `services.dnsdist.dnscrypt.providerKey`

The filepath to the provider secret key. If not given a new provider key pair will be generated in /var/lib/dnsdist on the first run.

> **Note:** The file must be readable by the dnsdist user/group.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/dnsdist.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/dnsdist.nix)

## `services.dnsdist.dnscrypt.providerName`

The name that will be given to this DNSCrypt resolver.

> **Note:** The provider name must start with `2.dnscrypt-cert.`.

**Type:** `string`

**Default:**

```nix
2.dnscrypt-cert.${config.networking.hostName}
```

**Example:**

```nix
"2.dnscrypt-cert.myresolver"
```

**Declared in:** [nixos/modules/services/networking/dnsdist.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/dnsdist.nix)

## `services.dnsdist.extraConfig`

Extra lines to be added verbatim to dnsdist.conf.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/dnsdist.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/dnsdist.nix)

## `services.dnsdist.listenAddress`

Listen IP address

**Type:** `string`

**Default:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/networking/dnsdist.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/dnsdist.nix)

## `services.dnsdist.listenPort`

Listen port

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
53
```

**Declared in:** [nixos/modules/services/networking/dnsdist.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/dnsdist.nix)
