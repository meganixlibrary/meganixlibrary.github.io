---
title: "services.kvrocks"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.kvrocks"
license: "MIT"
options: 11
---

# services.kvrocks

## `services.kvrocks.enable`

Whether to enable the Kvrocks server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/databases/kvrocks.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/kvrocks.nix)

## `services.kvrocks.package`

The kvrocks package to use.

**Type:** `package`

**Default:**

```nix
pkgs.kvrocks
```

**Declared in:** [nixos/modules/services/databases/kvrocks.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/kvrocks.nix)

## `services.kvrocks.group`

Group under which Kvrocks runs.

**Type:** `string`

**Default:**

```nix
"kvrocks"
```

**Declared in:** [nixos/modules/services/databases/kvrocks.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/kvrocks.nix)

## `services.kvrocks.openFirewall`

Whether to open the firewall for the kvrocks port.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/databases/kvrocks.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/kvrocks.nix)

## `services.kvrocks.settings`

Configuration for kvrocks. See <https://github.com/apache/kvrocks/blob/unstable/kvrocks.conf> for supported options.

List values are emitted as repeated keys (for example `rename-command`), except [`services.kvrocks.settings.bind`](#serviceskvrockssettingsbind) which is space-separated on a single line.

**Type:** `open submodule of attribute set of (atom (null, bool, int, float or string) or a list of them for duplicate keys)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  maxclients = 10000;
  rename-command = [
    "KEYS \"\""
    "FLUSHDB \"\""
  ];
  workers = 8;
}
```

**Declared in:** [nixos/modules/services/databases/kvrocks.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/kvrocks.nix)

## `services.kvrocks.settings.bind`

The addresses to bind to.

**Type:** `list of string`

**Default:**

```nix
[
  "127.0.0.1"
  "::1"
]
```

**Declared in:** [nixos/modules/services/databases/kvrocks.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/kvrocks.nix)

## `services.kvrocks.settings.dir`

Directory for database files.

**Type:** `string`

**Default:**

```nix
"/var/lib/kvrocks"
```

**Declared in:** [nixos/modules/services/databases/kvrocks.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/kvrocks.nix)

## `services.kvrocks.settings.port`

Accept connections on the specified port.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
6666
```

**Declared in:** [nixos/modules/services/databases/kvrocks.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/kvrocks.nix)

## `services.kvrocks.settings.unixsocket`

Unix socket path.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"/run/kvrocks/kvrocks.sock"
```

**Declared in:** [nixos/modules/services/databases/kvrocks.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/kvrocks.nix)

## `services.kvrocks.socketActivation`

Enable systemd socket activation for TCP. Requires exactly one address in [`services.kvrocks.settings.bind`](#serviceskvrockssettingsbind).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/databases/kvrocks.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/kvrocks.nix)

## `services.kvrocks.user`

User account under which Kvrocks runs.

**Type:** `string`

**Default:**

```nix
"kvrocks"
```

**Declared in:** [nixos/modules/services/databases/kvrocks.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/kvrocks.nix)
