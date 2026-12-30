---
title: "services.rqbit"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.rqbit"
license: "MIT"
options: 9
---

# services.rqbit

## `services.rqbit.enable`

Whether to enable rqbit BitTorrent daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/torrent/rqbit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/rqbit.nix)

## `services.rqbit.package`

The rqbit package to use.

**Type:** `package`

**Default:**

```nix
pkgs.rqbit
```

**Declared in:** [nixos/modules/services/torrent/rqbit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/rqbit.nix)

## `services.rqbit.downloadDir`

Directory where to download torrents.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/rqbit/downloads"
```

**Example:**

```nix
"/mnt/storage/torrents"
```

**Declared in:** [nixos/modules/services/torrent/rqbit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/rqbit.nix)

## `services.rqbit.group`

Group account under which rqbit runs.

**Type:** `string`

**Default:**

```nix
"rqbit"
```

**Declared in:** [nixos/modules/services/torrent/rqbit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/rqbit.nix)

## `services.rqbit.httpHost`

The listen host for the HTTP API.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Example:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/torrent/rqbit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/rqbit.nix)

## `services.rqbit.httpPort`

The listen port for the HTTP API.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
3030
```

**Declared in:** [nixos/modules/services/torrent/rqbit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/rqbit.nix)

## `services.rqbit.openFirewall`

Whether to enable opening of the HTTP and Peer ports in the firewall.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/torrent/rqbit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/rqbit.nix)

## `services.rqbit.peerPort`

The port to listen for incoming BitTorrent peer connections (TCP and uTP).

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
4240
```

**Declared in:** [nixos/modules/services/torrent/rqbit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/rqbit.nix)

## `services.rqbit.user`

User account under which rqbit runs.

**Type:** `string`

**Default:**

```nix
"rqbit"
```

**Declared in:** [nixos/modules/services/torrent/rqbit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/rqbit.nix)
