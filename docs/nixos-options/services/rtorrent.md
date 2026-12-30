---
title: "services.rtorrent"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.rtorrent"
license: "MIT"
options: 11
---

# services.rtorrent

## `services.rtorrent.enable`

Whether to enable rtorrent.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/torrent/rtorrent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/rtorrent.nix)

## `services.rtorrent.package`

The rtorrent package to use.

**Type:** `package`

**Default:**

```nix
pkgs.rtorrent
```

**Declared in:** [nixos/modules/services/torrent/rtorrent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/rtorrent.nix)

## `services.rtorrent.configText`

The content of `rtorrent.rc`. The [upstream example configuration](https://github.com/rakshasa/rtorrent/blob/master/doc/rtorrent.rc-example) adapted to the values specified in this module will be prepended using mkBefore. You can use mkForce to overwrite the config completely.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/torrent/rtorrent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/rtorrent.nix)

## `services.rtorrent.dataDir`

The directory where rtorrent stores its data files.

**Type:** `string`

**Default:**

```nix
"/var/lib/rtorrent"
```

**Declared in:** [nixos/modules/services/torrent/rtorrent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/rtorrent.nix)

## `services.rtorrent.dataPermissions`

Unix Permissions in octal on the rtorrent directory.

**Type:** `string`

**Default:**

```nix
"0750"
```

**Example:**

```nix
"0755"
```

**Declared in:** [nixos/modules/services/torrent/rtorrent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/rtorrent.nix)

## `services.rtorrent.downloadDir`

Where to put downloaded files.

**Type:** `string`

**Default:**

```nix
"${config.services.rtorrent.dataDir}/download"
```

**Declared in:** [nixos/modules/services/torrent/rtorrent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/rtorrent.nix)

## `services.rtorrent.group`

Group under which rtorrent runs.

**Type:** `string`

**Default:**

```nix
"rtorrent"
```

**Declared in:** [nixos/modules/services/torrent/rtorrent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/rtorrent.nix)

## `services.rtorrent.openFirewall`

Whether to open the firewall for the port in [`services.rtorrent.port`](#servicesrtorrentport).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/torrent/rtorrent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/rtorrent.nix)

## `services.rtorrent.port`

The rtorrent port.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
50000
```

**Declared in:** [nixos/modules/services/torrent/rtorrent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/rtorrent.nix)

## `services.rtorrent.rpcSocket`

RPC socket path.

**Type:** `string` (read only)

**Default:**

```nix
"/run/rtorrent/rpc.sock"
```

**Declared in:** [nixos/modules/services/torrent/rtorrent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/rtorrent.nix)

## `services.rtorrent.user`

User account under which rtorrent runs.

**Type:** `string`

**Default:**

```nix
"rtorrent"
```

**Declared in:** [nixos/modules/services/torrent/rtorrent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/rtorrent.nix)
