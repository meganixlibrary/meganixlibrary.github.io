---
title: "services.peerflix"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.peerflix"
license: "MIT"
options: 3
---

# services.peerflix

## `services.peerflix.enable`

Whether to enable peerflix service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/torrent/peerflix.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/peerflix.nix)

## `services.peerflix.downloadDir`

Peerflix temporary download directory.

**Type:** `absolute path`

**Default:**

```nix
"${config.services.peerflix.stateDir}/torrents"
```

**Declared in:** [nixos/modules/services/torrent/peerflix.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/peerflix.nix)

## `services.peerflix.stateDir`

Peerflix state directory.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/peerflix"
```

**Declared in:** [nixos/modules/services/torrent/peerflix.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/peerflix.nix)
