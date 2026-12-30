---
title: "services.etesync-dav"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.etesync-dav"
license: "MIT"
options: 7
---

# services.etesync-dav

## `services.etesync-dav.enable`

Whether to enable etesync-dav, end-to-end encrypted sync for contacts, calendars and tasks.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/etesync-dav.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/etesync-dav.nix)

## `services.etesync-dav.apiUrl`

The url to the etesync API.

**Type:** `string`

**Default:**

```nix
"https://api.etebase.com/partner/etesync/"
```

**Declared in:** [nixos/modules/services/misc/etesync-dav.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/etesync-dav.nix)

## `services.etesync-dav.host`

The server host address.

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/misc/etesync-dav.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/etesync-dav.nix)

## `services.etesync-dav.openFirewall`

Whether to open the firewall for the specified port.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/etesync-dav.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/etesync-dav.nix)

## `services.etesync-dav.port`

The server host port.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
37358
```

**Declared in:** [nixos/modules/services/misc/etesync-dav.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/etesync-dav.nix)

## `services.etesync-dav.sslCertificate`

Path to server SSL certificate. It will be copied into etesync-dav's data directory.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/var/etesync.crt"
```

**Declared in:** [nixos/modules/services/misc/etesync-dav.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/etesync-dav.nix)

## `services.etesync-dav.sslCertificateKey`

Path to server SSL certificate key. It will be copied into etesync-dav's data directory.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/var/etesync.key"
```

**Declared in:** [nixos/modules/services/misc/etesync-dav.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/etesync-dav.nix)
