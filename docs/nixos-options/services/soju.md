---
title: "services.soju"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.soju"
license: "MIT"
options: 12
---

# services.soju

## `services.soju.enable`

Whether to enable soju.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/soju.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/soju.nix)

## `services.soju.package`

The soju package to use.

**Type:** `package`

**Default:**

```nix
pkgs.soju
```

**Declared in:** [nixos/modules/services/networking/soju.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/soju.nix)

## `services.soju.acceptProxyIP`

Allow the specified IPs to act as a proxy. Proxys have the ability to overwrite the remote and local connection addresses (via the X-Forwarded-\* HTTP header fields). The special name "localhost" accepts the loopback addresses 127.0.0.0/8 and ::1/128. By default, all IPs are rejected.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/soju.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/soju.nix)

## `services.soju.adminSocket.enable`

Listen for admin connections from sojuctl at /run/soju/admin.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/soju.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/soju.nix)

## `services.soju.configFile`

Path to config file. If this option is set, it will override any configuration done using other options, including `extraConfig`.

**Type:** `absolute path`

**Default:**

```nix
"Config file generated from other options."
```

**Example:**

```nix
./soju.conf
```

**Declared in:** [nixos/modules/services/networking/soju.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/soju.nix)

## `services.soju.extraConfig`

Lines added verbatim to the generated configuration file.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/soju.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/soju.nix)

## `services.soju.hostName`

Server hostname.

**Type:** `string`

**Default:**

```nix
config.networking.hostName
```

**Declared in:** [nixos/modules/services/networking/soju.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/soju.nix)

## `services.soju.httpOrigins`

List of allowed HTTP origins for WebSocket listeners. The parameters are interpreted as shell patterns, see `glob(7)`.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/soju.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/soju.nix)

## `services.soju.listen`

Where soju should listen for incoming connections. See the `listen` directive in `soju(1)`.

**Type:** `list of string`

**Default:**

```nix
[
  ":6697"
]
```

**Declared in:** [nixos/modules/services/networking/soju.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/soju.nix)

## `services.soju.messageStoreDriver`

Set the storage backend for IRC messages.

**Type:** `one of "db", "fs", "memory"`

**Default:**

```nix
"fs"
```

**Declared in:** [nixos/modules/services/networking/soju.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/soju.nix)

## `services.soju.tlsCertificate`

Path to server TLS certificate.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/var/host.cert"
```

**Declared in:** [nixos/modules/services/networking/soju.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/soju.nix)

## `services.soju.tlsCertificateKey`

Path to server TLS certificate key.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/var/host.key"
```

**Declared in:** [nixos/modules/services/networking/soju.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/soju.nix)
