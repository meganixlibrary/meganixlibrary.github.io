---
title: "services.snapserver"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.snapserver"
license: "MIT"
options: 15
---

# services.snapserver

## `services.snapserver.enable`

Whether to enable snapserver.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/audio/snapserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/snapserver.nix)

## `services.snapserver.package`

The snapcast package to use.

**Type:** `package`

**Default:**

```nix
pkgs.snapcast
```

**Declared in:** [nixos/modules/services/audio/snapserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/snapserver.nix)

## `services.snapserver.openFirewall`

Whether to automatically open the specified ports in the firewall.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/audio/snapserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/snapserver.nix)

## `services.snapserver.settings`

Snapserver configuration.

Refer to the [example configuration](https://github.com/badaix/snapcast/blob/develop/server/etc/snapserver.conf) for possible options.

**Type:** `open submodule of attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string) or a list of them for duplicate keys)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/audio/snapserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/snapserver.nix)

## `services.snapserver.settings.http.enabled`

Whether to enable the HTTP JSON-RPC.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/audio/snapserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/snapserver.nix)

## `services.snapserver.settings.http.bind_to_address`

Address to listen on for snapclient connections.

**Type:** `unspecified value`

**Default:**

```nix
"::"
```

**Declared in:** [nixos/modules/services/audio/snapserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/snapserver.nix)

## `services.snapserver.settings.http.doc_root`

Path to serve from the HTTP servers root.

**Type:** `null or absolute path`

**Default:**

```nix
pkgs.snapweb
```

**Declared in:** [nixos/modules/services/audio/snapserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/snapserver.nix)

## `services.snapserver.settings.http.port`

Port to listen on for snapclient connections.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
1780
```

**Declared in:** [nixos/modules/services/audio/snapserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/snapserver.nix)

## `services.snapserver.settings.stream.source`

One or multiple URIs to PCM input streams.

**Type:** `string or list of string`

**Example:**

```nix
"pipe:///tmp/snapfifo?name=default"
```

**Declared in:** [nixos/modules/services/audio/snapserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/snapserver.nix)

## `services.snapserver.settings.tcp-control.enabled`

Whether to enable the TCP JSON-RPC.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/audio/snapserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/snapserver.nix)

## `services.snapserver.settings.tcp-control.bind_to_address`

Address to listen on for snapclient connections.

**Type:** `unspecified value`

**Default:**

```nix
"::"
```

**Declared in:** [nixos/modules/services/audio/snapserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/snapserver.nix)

## `services.snapserver.settings.tcp-control.port`

Port to listen on for snapclient connections.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
1705
```

**Declared in:** [nixos/modules/services/audio/snapserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/snapserver.nix)

## `services.snapserver.settings.tcp-streaming.enabled`

Whether to enable streaming via TCP.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/audio/snapserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/snapserver.nix)

## `services.snapserver.settings.tcp-streaming.bind_to_address`

Address to listen on for snapclient connections.

**Type:** `unspecified value`

**Default:**

```nix
"::"
```

**Declared in:** [nixos/modules/services/audio/snapserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/snapserver.nix)

## `services.snapserver.settings.tcp-streaming.port`

Port to listen on for snapclient connections.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
1704
```

**Declared in:** [nixos/modules/services/audio/snapserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/snapserver.nix)
