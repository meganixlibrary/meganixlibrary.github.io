---
title: "services.kubo"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.kubo"
license: "MIT"
options: 22
---

# services.kubo

## `services.kubo.enable`

Whether to enable the Interplanetary File System (WARNING: may cause severe network degradation). NOTE: after enabling this option and rebuilding your system, you need to log out and back in for the `IPFS_PATH` environment variable to be present in your shell. Until you do that, the CLI tools won't be able to talk to the daemon by default .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/network-filesystems/kubo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/kubo.nix)

## `services.kubo.enableGC`

Whether to enable automatic garbage collection

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/network-filesystems/kubo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/kubo.nix)

## `services.kubo.package`

The kubo package to use.

**Type:** `package`

**Default:**

```nix
pkgs.kubo
```

**Declared in:** [nixos/modules/services/network-filesystems/kubo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/kubo.nix)

## `services.kubo.autoMigrate`

Whether Kubo should try to migrate its filesystem repository automatically.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/network-filesystems/kubo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/kubo.nix)

## `services.kubo.autoMount`

Whether Kubo should try to mount /ipfs, /ipns and /mfs at startup.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/network-filesystems/kubo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/kubo.nix)

## `services.kubo.dataDir`

The data dir for Kubo

**Type:** `string`

**Default:**

```nix
if lib.versionAtLeast config.system.stateVersion "17.09"
then "/var/lib/ipfs"
else "/var/lib/ipfs/.ipfs"
```

**Declared in:** [nixos/modules/services/network-filesystems/kubo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/kubo.nix)

## `services.kubo.defaultMode`

systemd service that is enabled by default

**Type:** `one of "online", "offline", "norouting"`

**Default:**

```nix
"online"
```

**Declared in:** [nixos/modules/services/network-filesystems/kubo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/kubo.nix)

## `services.kubo.emptyRepo`

If set to false, the repo will be initialized with help files

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/network-filesystems/kubo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/kubo.nix)

## `services.kubo.extraFlags`

Extra flags passed to the Kubo daemon

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/network-filesystems/kubo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/kubo.nix)

## `services.kubo.group`

Group under which the Kubo daemon runs

**Type:** `string`

**Default:**

```nix
"ipfs"
```

**Declared in:** [nixos/modules/services/network-filesystems/kubo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/kubo.nix)

## `services.kubo.localDiscovery`

Whether to enable local discovery for the Kubo daemon. This will allow Kubo to scan ports on your local network. Some hosting services will ban you if you do this.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/network-filesystems/kubo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/kubo.nix)

## `services.kubo.serviceFdlimit`

The fdlimit for the Kubo systemd unit or `null` to have the daemon attempt to manage it

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Example:**

```nix
65536
```

**Declared in:** [nixos/modules/services/network-filesystems/kubo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/kubo.nix)

## `services.kubo.settings`

Attrset of daemon configuration. See <https://github.com/ipfs/kubo/blob/master/docs/config.md> for reference. You can't set `Identity` or `Pinning`.

**Type:** `open submodule of (JSON value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  Bootstrap = [
    "/ip4/128.199.219.111/tcp/4001/ipfs/QmSoLSafTMBsPKadTEgaXctDQVcqN88CNLHXMkTNwMKPnu"
    "/ip4/162.243.248.213/tcp/4001/ipfs/QmSoLueR4xBeUbY9WZ9xGUUxunbKWcrNFTDAadQJmocnWm"
  ];
  Datastore = {
    StorageMax = "100GB";
  };
  Discovery = {
    MDNS = {
      Enabled = false;
    };
  };
  Swarm = {
    AddrFilters = null;
  };
}
```

**Declared in:** [nixos/modules/services/network-filesystems/kubo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/kubo.nix)

## `services.kubo.settings.Addresses.API`

Multiaddr or array of multiaddrs describing the address to serve the local HTTP API on. In addition to the multiaddrs listed here, the daemon will also listen on a Unix domain socket. To allow the ipfs CLI tools to communicate with the daemon over that socket, add your user to the correct group, e.g. `users.users.alice.extraGroups = [ config.services.kubo.group ];`

**Type:** `string or list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/network-filesystems/kubo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/kubo.nix)

## `services.kubo.settings.Addresses.Gateway`

Where the IPFS Gateway can be reached

**Type:** `string or list of string`

**Default:**

```nix
"/ip4/127.0.0.1/tcp/8080"
```

**Declared in:** [nixos/modules/services/network-filesystems/kubo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/kubo.nix)

## `services.kubo.settings.Addresses.Swarm`

Where Kubo listens for incoming p2p connections

**Type:** `list of string`

**Default:**

```nix
[
  "/ip4/0.0.0.0/tcp/4001"
  "/ip6/::/tcp/4001"
  "/ip4/0.0.0.0/udp/4001/quic-v1"
  "/ip4/0.0.0.0/udp/4001/quic-v1/webtransport"
  "/ip4/0.0.0.0/udp/4001/webrtc-direct"
  "/ip6/::/udp/4001/quic-v1"
  "/ip6/::/udp/4001/quic-v1/webtransport"
  "/ip6/::/udp/4001/webrtc-direct"
]
```

**Declared in:** [nixos/modules/services/network-filesystems/kubo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/kubo.nix)

## `services.kubo.settings.Mounts.FuseAllowOther`

Allow all users to access the FUSE mount points

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/network-filesystems/kubo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/kubo.nix)

## `services.kubo.settings.Mounts.IPFS`

Where to mount the IPFS namespace to

**Type:** `string`

**Default:**

```nix
"/ipfs"
```

**Declared in:** [nixos/modules/services/network-filesystems/kubo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/kubo.nix)

## `services.kubo.settings.Mounts.IPNS`

Where to mount the IPNS namespace to

**Type:** `string`

**Default:**

```nix
"/ipns"
```

**Declared in:** [nixos/modules/services/network-filesystems/kubo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/kubo.nix)

## `services.kubo.settings.Mounts.MFS`

Where to mount the MFS namespace to

**Type:** `string`

**Default:**

```nix
"/mfs"
```

**Declared in:** [nixos/modules/services/network-filesystems/kubo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/kubo.nix)

## `services.kubo.startWhenNeeded`

Whether to use socket activation to start Kubo when needed.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/network-filesystems/kubo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/kubo.nix)

## `services.kubo.user`

User under which the Kubo daemon runs

**Type:** `string`

**Default:**

```nix
"ipfs"
```

**Declared in:** [nixos/modules/services/network-filesystems/kubo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/kubo.nix)
