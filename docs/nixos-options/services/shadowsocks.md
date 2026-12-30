---
title: "services.shadowsocks"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.shadowsocks"
license: "MIT"
options: 12
---

# services.shadowsocks

## `services.shadowsocks.enable`

Whether to run shadowsocks-libev shadowsocks server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/shadowsocks.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/shadowsocks.nix)

## `services.shadowsocks.package`

The Shadowsocks package to use.

**Type:** `package`

**Default:**

```nix
pkgs.shadowsocks-libev
```

**Declared in:** [nixos/modules/services/networking/shadowsocks.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/shadowsocks.nix)

## `services.shadowsocks.encryptionMethod`

Encryption method. See <https://github.com/shadowsocks/shadowsocks-org/wiki/AEAD-Ciphers>.

**Type:** `string`

**Default:**

```nix
"chacha20-ietf-poly1305"
```

**Declared in:** [nixos/modules/services/networking/shadowsocks.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/shadowsocks.nix)

## `services.shadowsocks.extraConfig`

Additional configuration for shadowsocks that is not covered by the provided options. The provided attrset will be serialized to JSON and has to contain valid shadowsocks options. Unfortunately most additional options are undocumented but it's easy to find out what is available by looking into the source code of <https://github.com/shadowsocks/shadowsocks-libev/blob/master/src/jconf.c>

**Type:** `attribute set`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  nameserver = "8.8.8.8";
}
```

**Declared in:** [nixos/modules/services/networking/shadowsocks.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/shadowsocks.nix)

## `services.shadowsocks.fastOpen`

use TCP fast-open

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/shadowsocks.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/shadowsocks.nix)

## `services.shadowsocks.localAddress`

Local addresses to which the server binds. Note: shadowsocks-rust accepts only string parameter.

**Type:** `string or list of string`

**Default:**

```nix
[
  "[::0]"
  "0.0.0.0"
]
```

**Declared in:** [nixos/modules/services/networking/shadowsocks.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/shadowsocks.nix)

## `services.shadowsocks.mode`

Relay protocols.

**Type:** `one of "tcp_only", "tcp_and_udp", "udp_only"`

**Default:**

```nix
"tcp_and_udp"
```

**Declared in:** [nixos/modules/services/networking/shadowsocks.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/shadowsocks.nix)

## `services.shadowsocks.password`

Password for connecting clients.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/shadowsocks.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/shadowsocks.nix)

## `services.shadowsocks.passwordFile`

Password file with a password for connecting clients.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/shadowsocks.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/shadowsocks.nix)

## `services.shadowsocks.plugin`

SIP003 plugin for shadowsocks

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"${pkgs.shadowsocks-v2ray-plugin}/bin/v2ray-plugin"
```

**Declared in:** [nixos/modules/services/networking/shadowsocks.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/shadowsocks.nix)

## `services.shadowsocks.pluginOpts`

Options to pass to the plugin if one was specified

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"server;host=example.com"
```

**Declared in:** [nixos/modules/services/networking/shadowsocks.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/shadowsocks.nix)

## `services.shadowsocks.port`

Port which the server uses.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8388
```

**Declared in:** [nixos/modules/services/networking/shadowsocks.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/shadowsocks.nix)
