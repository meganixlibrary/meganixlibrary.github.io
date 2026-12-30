---
title: "services.umurmur"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.umurmur"
license: "MIT"
options: 18
---

# services.umurmur

## `services.umurmur.enable`

Whether to enable uMurmur Mumble server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/umurmur.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/umurmur.nix)

## `services.umurmur.package`

The umurmur package to use.

**Type:** `package`

**Default:**

```nix
pkgs.umurmur
```

**Declared in:** [nixos/modules/services/networking/umurmur.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/umurmur.nix)

## `services.umurmur.configFile`

Configuration file, default is generated from config.service.umurmur.settings

**Type:** `absolute path`

**Default:**

```nix
"Configuration file, default is generated from config.service.umurmur.settings"
```

**Declared in:** [nixos/modules/services/networking/umurmur.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/umurmur.nix)

## `services.umurmur.openFirewall`

Open ports in the firewall for the uMurmur Mumble server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/umurmur.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/umurmur.nix)

## `services.umurmur.settings`

Settings of uMurmur. For reference see <https://github.com/umurmur/umurmur/blob/master/umurmur.conf.example>

**Type:** `open submodule of uMurmur config value`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/umurmur.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/umurmur.nix)

## `services.umurmur.settings.bindaddr`

IPv4 address to bind to. Defaults binding on all addresses.

**Type:** `string`

**Default:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/networking/umurmur.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/umurmur.nix)

## `services.umurmur.settings.bindaddr6`

IPv6 address to bind to. Defaults binding on all addresses.

**Type:** `string`

**Default:**

```nix
"::"
```

**Declared in:** [nixos/modules/services/networking/umurmur.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/umurmur.nix)

## `services.umurmur.settings.bindport`

Port to bind to (UDP and TCP).

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
64739
```

**Declared in:** [nixos/modules/services/networking/umurmur.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/umurmur.nix)

## `services.umurmur.settings.ca_path`

Path to your SSL CA certificate.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/umurmur.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/umurmur.nix)

## `services.umurmur.settings.certificate`

Path to your SSL certificate. Generates self-signed automatically if not exists.

**Type:** `string`

**Default:**

```nix
"/var/lib/private/umurmur/cert.crt"
```

**Declared in:** [nixos/modules/services/networking/umurmur.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/umurmur.nix)

## `services.umurmur.settings.channel_links`

Channel tree definitions.

**Type:** `list of (attribute set)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    destination = "Red team";
    source = "Lobby";
  }
]
```

**Declared in:** [nixos/modules/services/networking/umurmur.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/umurmur.nix)

## `services.umurmur.settings.channels`

Channel tree definitions.

**Type:** `list of (attribute set)`

**Default:**

```nix
[
  {
    description = "Root channel.";
    name = "root";
    noenter = false;
    parent = "";
  }
]
```

**Declared in:** [nixos/modules/services/networking/umurmur.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/umurmur.nix)

## `services.umurmur.settings.default_channel`

The channel in which users will appear in when connecting.

**Type:** `string`

**Default:**

```nix
"root"
```

**Declared in:** [nixos/modules/services/networking/umurmur.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/umurmur.nix)

## `services.umurmur.settings.max_bandwidth`

Maximum bandwidth (in bits per second) that clients may send speech at.

**Type:** `signed integer`

**Default:**

```nix
48000
```

**Declared in:** [nixos/modules/services/networking/umurmur.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/umurmur.nix)

## `services.umurmur.settings.max_users`

Maximum number of concurrent clients allowed.

**Type:** `signed integer`

**Default:**

```nix
10
```

**Declared in:** [nixos/modules/services/networking/umurmur.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/umurmur.nix)

## `services.umurmur.settings.password`

Required password to join server, if specified.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/umurmur.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/umurmur.nix)

## `services.umurmur.settings.private_key`

Path to your SSL key. Generates self-signed automatically if not exists.

**Type:** `string`

**Default:**

```nix
"/var/lib/private/umurmur/key.key"
```

**Declared in:** [nixos/modules/services/networking/umurmur.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/umurmur.nix)

## `services.umurmur.settings.welcometext`

Welcome message for connected clients.

**Type:** `null or string`

**Default:**

```nix
"Welcome to uMurmur!"
```

**Declared in:** [nixos/modules/services/networking/umurmur.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/umurmur.nix)
