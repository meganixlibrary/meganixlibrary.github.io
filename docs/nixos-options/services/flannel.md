---
title: "services.flannel"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.flannel"
license: "MIT"
options: 18
---

# services.flannel

## `services.flannel.enable`

Whether to enable flannel.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/flannel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/flannel.nix)

## `services.flannel.package`

The flannel package to use.

**Type:** `package`

**Default:**

```nix
pkgs.flannel
```

**Declared in:** [nixos/modules/services/networking/flannel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/flannel.nix)

## `services.flannel.backend`

Type of backend to use and specific configurations for that backend.

**Type:** `attribute set`

**Default:**

```nix
{
  Type = "vxlan";
}
```

**Declared in:** [nixos/modules/services/networking/flannel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/flannel.nix)

## `services.flannel.etcd.caFile`

Etcd certificate authority file

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/flannel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/flannel.nix)

## `services.flannel.etcd.certFile`

Etcd cert file

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/flannel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/flannel.nix)

## `services.flannel.etcd.endpoints`

Etcd endpoints

**Type:** `list of string`

**Default:**

```nix
[
  "http://127.0.0.1:2379"
]
```

**Declared in:** [nixos/modules/services/networking/flannel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/flannel.nix)

## `services.flannel.etcd.keyFile`

Etcd key file

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/flannel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/flannel.nix)

## `services.flannel.etcd.prefix`

Etcd key prefix

**Type:** `string`

**Default:**

```nix
"/coreos.com/network"
```

**Declared in:** [nixos/modules/services/networking/flannel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/flannel.nix)

## `services.flannel.extraNetworkConfig`

Extra configuration to be added to the net-conf.json/etcd-backed network configuration.

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  EnableIPv6 = true;
}
```

**Declared in:** [nixos/modules/services/networking/flannel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/flannel.nix)

## `services.flannel.iface`

Interface to use (IP or name) for inter-host communication. Defaults to the interface for the default route on the machine.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/flannel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/flannel.nix)

## `services.flannel.kubeconfig`

Path to kubeconfig to use for storing flannel config using the Kubernetes API

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/flannel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/flannel.nix)

## `services.flannel.network`

IPv4 network in CIDR format to use for the entire flannel network

**Type:** `string`

**Declared in:** [nixos/modules/services/networking/flannel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/flannel.nix)

## `services.flannel.nodeName`

Needed when running with Kubernetes as backend as this cannot be auto-detected";

**Type:** `null or string`

**Default:**

```nix
config.networking.fqdnOrHostName
```

**Example:**

```nix
"node1.example.com"
```

**Declared in:** [nixos/modules/services/networking/flannel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/flannel.nix)

## `services.flannel.publicIp`

IP accessible by other nodes for inter-host communication. Defaults to the IP of the interface being used for communication.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/flannel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/flannel.nix)

## `services.flannel.storageBackend`

Determines where flannel stores its configuration at runtime

**Type:** `one of "etcd", "kubernetes"`

**Default:**

```nix
"etcd"
```

**Declared in:** [nixos/modules/services/networking/flannel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/flannel.nix)

## `services.flannel.subnetLen`

The size of the subnet allocated to each host. Defaults to 24 (i.e. /24) unless the Network was configured to be smaller than a /24 in which case it is one less than the network.

**Type:** `signed integer`

**Default:**

```nix
24
```

**Declared in:** [nixos/modules/services/networking/flannel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/flannel.nix)

## `services.flannel.subnetMax`

The end of IP range which the subnet allocation should start with. Defaults to the last subnet of Network.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/flannel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/flannel.nix)

## `services.flannel.subnetMin`

The beginning of IP range which the subnet allocation should start with. Defaults to the first subnet of Network.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/flannel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/flannel.nix)
