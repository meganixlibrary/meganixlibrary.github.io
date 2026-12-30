---
title: "services.etcd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.etcd"
license: "MIT"
options: 22
---

# services.etcd

## `services.etcd.enable`

Whether to enable etcd.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/databases/etcd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/etcd.nix)

## `services.etcd.package`

The etcd package to use.

**Type:** `package`

**Default:**

```nix
pkgs.etcd
```

**Declared in:** [nixos/modules/services/databases/etcd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/etcd.nix)

## `services.etcd.advertiseClientUrls`

Etcd list of this member's client URLs to advertise to the rest of the cluster.

**Type:** `list of string`

**Default:**

```nix
config.services.etcd.listenClientUrls
```

**Declared in:** [nixos/modules/services/databases/etcd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/etcd.nix)

## `services.etcd.certFile`

Cert file to use for clients

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/databases/etcd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/etcd.nix)

## `services.etcd.clientCertAuth`

Whether to use certs for client authentication

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/databases/etcd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/etcd.nix)

## `services.etcd.dataDir`

Etcd data directory.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/etcd"
```

**Declared in:** [nixos/modules/services/databases/etcd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/etcd.nix)

## `services.etcd.discovery`

Etcd discovery url

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/databases/etcd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/etcd.nix)

## `services.etcd.extraConf`

Etcd extra configuration. See <https://github.com/coreos/etcd/blob/master/Documentation/op-guide/configuration.md#configuration-flags>

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "CORS" = "*";
  "NAME" = "default-name";
  "MAX_RESULT_BUFFER" = "1024";
  "MAX_CLUSTER_SIZE" = "9";
  "MAX_RETRY_ATTEMPTS" = "3";
}
```

**Declared in:** [nixos/modules/services/databases/etcd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/etcd.nix)

## `services.etcd.initialAdvertisePeerUrls`

Etcd list of this member's peer URLs to advertise to rest of the cluster.

**Type:** `list of string`

**Default:**

```nix
config.services.etcd.listenPeerUrls
```

**Declared in:** [nixos/modules/services/databases/etcd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/etcd.nix)

## `services.etcd.initialCluster`

Etcd initial cluster configuration for bootstrapping.

**Type:** `list of string`

**Default:**

```nix
["${config.services.etcd.name}=http://127.0.0.1:2380"]
```

**Declared in:** [nixos/modules/services/databases/etcd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/etcd.nix)

## `services.etcd.initialClusterState`

Etcd initial cluster configuration for bootstrapping.

**Type:** `one of "new", "existing"`

**Default:**

```nix
"new"
```

**Declared in:** [nixos/modules/services/databases/etcd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/etcd.nix)

## `services.etcd.initialClusterToken`

Etcd initial cluster token for etcd cluster during bootstrap.

**Type:** `string`

**Default:**

```nix
"etcd-cluster"
```

**Declared in:** [nixos/modules/services/databases/etcd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/etcd.nix)

## `services.etcd.keyFile`

Key file to use for clients

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/databases/etcd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/etcd.nix)

## `services.etcd.listenClientUrls`

Etcd list of URLs to listen on for client traffic.

**Type:** `list of string`

**Default:**

```nix
[
  "http://127.0.0.1:2379"
]
```

**Declared in:** [nixos/modules/services/databases/etcd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/etcd.nix)

## `services.etcd.listenPeerUrls`

Etcd list of URLs to listen on for peer traffic.

**Type:** `list of string`

**Default:**

```nix
[
  "http://127.0.0.1:2380"
]
```

**Declared in:** [nixos/modules/services/databases/etcd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/etcd.nix)

## `services.etcd.name`

Etcd unique node name.

**Type:** `string`

**Default:**

```nix
config.networking.hostName
```

**Declared in:** [nixos/modules/services/databases/etcd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/etcd.nix)

## `services.etcd.openFirewall`

Open etcd ports in the firewall. Ports opened:

- 2379/tcp for client requests
- 2380/tcp for peer communication

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/databases/etcd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/etcd.nix)

## `services.etcd.peerCertFile`

Cert file to use for peer to peer communication

**Type:** `null or absolute path`

**Default:**

```nix
config.services.etcd.certFile
```

**Declared in:** [nixos/modules/services/databases/etcd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/etcd.nix)

## `services.etcd.peerClientCertAuth`

Whether to check all incoming peer requests from the cluster for valid client certificates signed by the supplied CA

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/databases/etcd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/etcd.nix)

## `services.etcd.peerKeyFile`

Key file to use for peer to peer communication

**Type:** `null or absolute path`

**Default:**

```nix
config.services.etcd.keyFile
```

**Declared in:** [nixos/modules/services/databases/etcd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/etcd.nix)

## `services.etcd.peerTrustedCaFile`

Certificate authority file to use for peer to peer communication

**Type:** `null or absolute path`

**Default:**

```nix
config.services.etcd.trustedCaFile
```

**Declared in:** [nixos/modules/services/databases/etcd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/etcd.nix)

## `services.etcd.trustedCaFile`

Certificate authority file to use for clients

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/databases/etcd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/etcd.nix)
