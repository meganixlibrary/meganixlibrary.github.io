---
title: "services.torrentstream"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.torrentstream"
license: "MIT"
options: 5
---

# services.torrentstream

## `services.torrentstream.enable`

Whether to enable TorrentStream daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/torrent/torrentstream.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/torrentstream.nix)

## `services.torrentstream.package`

The torrentstream package to use.

**Type:** `package`

**Default:**

```nix
pkgs.torrentstream
```

**Declared in:** [nixos/modules/services/torrent/torrentstream.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/torrentstream.nix)

## `services.torrentstream.address`

Address to listen on.

**Type:** `string`

**Default:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/torrent/torrentstream.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/torrentstream.nix)

## `services.torrentstream.openFirewall`

Open ports in the firewall for TorrentStream daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/torrent/torrentstream.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/torrentstream.nix)

## `services.torrentstream.port`

TorrentStream port.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
5082
```

**Declared in:** [nixos/modules/services/torrent/torrentstream.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/torrentstream.nix)
