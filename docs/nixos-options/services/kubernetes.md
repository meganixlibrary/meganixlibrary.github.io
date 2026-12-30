---
title: "services.kubernetes"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.kubernetes"
license: "MIT"
options: 108
---

# services.kubernetes

**Parts of this page:**

- [services.kubernetes.apiserver](kubernetes/apiserver.md): 36 options

## `services.kubernetes.package`

The kubernetes package to use.

**Type:** `package`

**Default:**

```nix
pkgs.kubernetes
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/default.nix)

## `services.kubernetes.addonManager.enable`

Whether to enable Kubernetes addon manager.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/addon-manager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/addon-manager.nix)

## `services.kubernetes.addonManager.addons`

Kubernetes addons (any kind of Kubernetes resource can be an addon).

**Type:** `attribute set of ((attribute set) or list of (attribute set))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "my-service" = {
    "apiVersion" = "v1";
    "kind" = "Service";
    "metadata" = {
      "name" = "my-service";
      "namespace" = "default";
    };
    "spec" = { ... };
  };
}
// import <nixpkgs/nixos/modules/services/cluster/kubernetes/dns.nix> { cfg = config.services.kubernetes; };
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/addon-manager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/addon-manager.nix)

## `services.kubernetes.addonManager.bootstrapAddons`

Bootstrap addons are like regular addons, but they are applied with cluster-admin rights. They are applied at addon-manager startup only.

**Type:** `attribute set of (attribute set)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "my-service" = {
    "apiVersion" = "v1";
    "kind" = "Service";
    "metadata" = {
      "name" = "my-service";
      "namespace" = "default";
    };
    "spec" = { ... };
  };
}
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/addon-manager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/addon-manager.nix)

## `services.kubernetes.addons.dns.enable`

Whether to enable kubernetes dns addon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/addons/dns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/addons/dns.nix)

## `services.kubernetes.addons.dns.clusterDomain`

Dns cluster domain

**Type:** `string`

**Default:**

```nix
"cluster.local"
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/addons/dns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/addons/dns.nix)

## `services.kubernetes.addons.dns.clusterIp`

Dns addon clusterIP

**Type:** `string`

**Default:**

The `x.y.z.254` IP of\
`config.services.kubernetes.apiserver.serviceClusterIpRange`.

**Declared in:** [nixos/modules/services/cluster/kubernetes/addons/dns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/addons/dns.nix)

## `services.kubernetes.addons.dns.corednsImage`

Docker image to seed for the CoreDNS container.

**Type:** `package`

**Default:**

```nix
<derivation docker-image-coredns.tar.gz>
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/addons/dns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/addons/dns.nix)

## `services.kubernetes.addons.dns.corefile`

Custom coredns corefile configuration.

See: <https://coredns.io/manual/toc/#configuration>.

**Type:** `string`

**Default:**

```nix
''
  .:10053 {
    errors
    health :10054
    kubernetes ${config.services.kubernetes.addons.dns.clusterDomain} in-addr.arpa ip6.arpa {
      pods insecure
      fallthrough in-addr.arpa ip6.arpa
    }
    prometheus :10055
    forward . /etc/resolv.conf
    cache 30
    loop
    reload
    loadbalance
  }
''
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/addons/dns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/addons/dns.nix)

## `services.kubernetes.addons.dns.reconcileMode`

Controls the addon manager reconciliation mode for the DNS addon.

Setting reconcile mode to EnsureExists makes it possible to tailor DNS behavior by editing the coredns ConfigMap.

See: <https://github.com/kubernetes/kubernetes/blob/master/cluster/addons/addon-manager/README.md>.

**Type:** `one of "Reconcile", "EnsureExists"`

**Default:**

```nix
"Reconcile"
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/addons/dns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/addons/dns.nix)

## `services.kubernetes.addons.dns.replicas`

Number of DNS pod replicas to deploy in the cluster.

**Type:** `signed integer`

**Default:**

```nix
2
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/addons/dns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/addons/dns.nix)

## `services.kubernetes.apiserverAddress`

Clusterwide accessible address for the kubernetes apiserver, including protocol and optional port.

**Type:** `string`

**Example:**

```nix
"https://kubernetes-apiserver.example.com:6443"
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/default.nix)

## `services.kubernetes.caFile`

Default kubernetes certificate authority

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/default.nix)

## `services.kubernetes.clusterCidr`

Kubernetes controller manager and proxy CIDR Range for Pods in cluster.

**Type:** `null or string`

**Default:**

```nix
"10.1.0.0/16"
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/default.nix)

## `services.kubernetes.controllerManager.enable`

Whether to enable Kubernetes controller manager.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/controller-manager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/controller-manager.nix)

## `services.kubernetes.controllerManager.allocateNodeCIDRs`

Whether to automatically allocate CIDR ranges for cluster nodes.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/controller-manager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/controller-manager.nix)

## `services.kubernetes.controllerManager.bindAddress`

Kubernetes controller manager listening address.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/controller-manager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/controller-manager.nix)

## `services.kubernetes.controllerManager.clusterCidr`

Kubernetes CIDR Range for Pods in cluster.

**Type:** `string`

**Default:**

```nix
config.services.kubernetes.clusterCidr
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/controller-manager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/controller-manager.nix)

## `services.kubernetes.controllerManager.extraOpts`

Kubernetes controller manager extra command line options.

**Type:** `strings concatenated with " "`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/controller-manager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/controller-manager.nix)

## `services.kubernetes.controllerManager.featureGates`

Attribute set of feature gates.

**Type:** `attribute set of boolean`

**Default:**

```nix
config.services.kubernetes.featureGates
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/controller-manager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/controller-manager.nix)

## `services.kubernetes.controllerManager.kubeconfig.caFile`

Kubernetes controller manager certificate authority file used to connect to kube-apiserver.

**Type:** `null or absolute path`

**Default:**

```nix
config.services.kubernetes.caFile
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/controller-manager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/controller-manager.nix)

## `services.kubernetes.controllerManager.kubeconfig.certFile`

Kubernetes controller manager client certificate file used to connect to kube-apiserver.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/controller-manager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/controller-manager.nix)

## `services.kubernetes.controllerManager.kubeconfig.keyFile`

Kubernetes controller manager client key file used to connect to kube-apiserver.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/controller-manager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/controller-manager.nix)

## `services.kubernetes.controllerManager.kubeconfig.server`

Kubernetes controller manager kube-apiserver server address.

**Type:** `string`

**Declared in:** [nixos/modules/services/cluster/kubernetes/controller-manager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/controller-manager.nix)

## `services.kubernetes.controllerManager.leaderElect`

Whether to start leader election before executing main loop.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/controller-manager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/controller-manager.nix)

## `services.kubernetes.controllerManager.rootCaFile`

Kubernetes controller manager certificate authority file included in service account's token secret.

**Type:** `null or absolute path`

**Default:**

```nix
config.services.kubernetes.caFile
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/controller-manager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/controller-manager.nix)

## `services.kubernetes.controllerManager.securePort`

Kubernetes controller manager secure listening port.

**Type:** `signed integer`

**Default:**

```nix
10252
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/controller-manager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/controller-manager.nix)

## `services.kubernetes.controllerManager.serviceAccountKeyFile`

Kubernetes controller manager PEM-encoded private RSA key file used to sign service account tokens

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/controller-manager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/controller-manager.nix)

## `services.kubernetes.controllerManager.tlsCertFile`

Kubernetes controller-manager certificate file.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/controller-manager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/controller-manager.nix)

## `services.kubernetes.controllerManager.tlsKeyFile`

Kubernetes controller-manager private key file.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/controller-manager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/controller-manager.nix)

## `services.kubernetes.controllerManager.verbosity`

Optional glog verbosity level for logging statements. See <https://github.com/kubernetes/community/blob/master/contributors/devel/logging.md>

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/controller-manager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/controller-manager.nix)

## `services.kubernetes.dataDir`

Kubernetes root directory for managing kubelet files.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/kubernetes"
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/default.nix)

## `services.kubernetes.easyCerts`

Automatically setup x509 certificates and keys for the entire cluster.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/default.nix)

## `services.kubernetes.featureGates`

List set of feature gates.

**Type:** `attribute set of boolean`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/default.nix)

## `services.kubernetes.flannel.enable`

Whether to enable flannel networking.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/flannel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/flannel.nix)

## `services.kubernetes.flannel.openFirewallPorts`

Whether to open the Flannel UDP ports in the firewall on all interfaces.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/flannel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/flannel.nix)

## `services.kubernetes.kubeconfig.caFile`

Default kubeconfig certificate authority file used to connect to kube-apiserver.

**Type:** `null or absolute path`

**Default:**

```nix
config.services.kubernetes.caFile
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/default.nix)

## `services.kubernetes.kubeconfig.certFile`

Default kubeconfig client certificate file used to connect to kube-apiserver.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/default.nix)

## `services.kubernetes.kubeconfig.keyFile`

Default kubeconfig client key file used to connect to kube-apiserver.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/default.nix)

## `services.kubernetes.kubeconfig.server`

Default kubeconfig kube-apiserver server address.

**Type:** `string`

**Declared in:** [nixos/modules/services/cluster/kubernetes/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/default.nix)

## `services.kubernetes.kubelet.enable`

Whether to enable Kubernetes kubelet.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/kubelet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/kubelet.nix)

## `services.kubernetes.kubelet.address`

Kubernetes kubelet info server listening address.

**Type:** `string`

**Default:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/kubelet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/kubelet.nix)

## `services.kubernetes.kubelet.clientCaFile`

Kubernetes apiserver CA file for client authentication.

**Type:** `null or absolute path`

**Default:**

```nix
config.services.kubernetes.caFile
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/kubelet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/kubelet.nix)

## `services.kubernetes.kubelet.clusterDns`

List of DNS resolvers (IP addresses) used inside containers.

Defaulted to [`services.kubernetes.addons.dns.clusterIp`](#serviceskubernetesaddonsdnsclusterip) when [`services.kubernetes.addons.dns.enable`](#serviceskubernetesaddonsdnsenable) is `true`.

Refer to the list of configuration attributes for [KubeletConfiguration](https://kubernetes.io/docs/reference/config-api/kubelet-config.v1beta1/#kubelet-config-k8s-io-v1beta1-KubeletConfiguration).

**Type:** `list of string`

**Default:**

```nix
[
  "10.1.0.1"
]
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/kubelet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/kubelet.nix)

## `services.kubernetes.kubelet.clusterDomain`

Search DNS domain used inside containers.

Refer to the list of configuration attributes for [KubeletConfiguration](https://kubernetes.io/docs/reference/config-api/kubelet-config.v1beta1/#kubelet-config-k8s-io-v1beta1-KubeletConfiguration).

**Type:** `string`

**Default:**

```nix
config.services.kubernetes.addons.dns.clusterDomain
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/kubelet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/kubelet.nix)

## `services.kubernetes.kubelet.cni.packages`

List of network plugin packages to install.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/kubelet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/kubelet.nix)

## `services.kubernetes.kubelet.cni.config`

Kubernetes CNI configuration.

**Type:** `list of (attribute set)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[{
  "cniVersion": "0.3.1",
  "name": "mynet",
  "type": "bridge",
  "bridge": "cni0",
  "isGateway": true,
  "ipMasq": true,
  "ipam": {
      "type": "host-local",
      "subnet": "10.22.0.0/16",
      "routes": [
          { "dst": "0.0.0.0/0" }
      ]
  }
} {
  "cniVersion": "0.3.1",
  "type": "loopback"
}]
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/kubelet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/kubelet.nix)

## `services.kubernetes.kubelet.cni.configDir`

Path to Kubernetes CNI configuration directory.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/kubelet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/kubelet.nix)

## `services.kubernetes.kubelet.containerRuntimeEndpoint`

Endpoint at which to find the container runtime api interface/socket

**Type:** `string`

**Default:**

```nix
"unix:///run/containerd/containerd.sock"
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/kubelet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/kubelet.nix)

## `services.kubernetes.kubelet.extraConfig`

Kubernetes kubelet extra configuration file entries.

See also [Set Kubelet Parameters Via A Configuration File](https://kubernetes.io/docs/tasks/administer-cluster/kubelet-config-file/) and [Kubelet Configuration](https://kubernetes.io/docs/reference/config-api/kubelet-config.v1beta1/).

**Type:** `attribute set of (JSON value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/kubelet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/kubelet.nix)

## `services.kubernetes.kubelet.extraOpts`

Kubernetes kubelet extra command line options.

**Type:** `strings concatenated with " "`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/kubelet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/kubelet.nix)

## `services.kubernetes.kubelet.featureGates`

Attribute set of feature gate

**Type:** `attribute set of boolean`

**Default:**

```nix
config.services.kubernetes.featureGates
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/kubelet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/kubelet.nix)

## `services.kubernetes.kubelet.healthz.bind`

Kubernetes kubelet healthz listening address.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/kubelet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/kubelet.nix)

## `services.kubernetes.kubelet.healthz.port`

Kubernetes kubelet healthz port.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
10248
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/kubelet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/kubelet.nix)

## `services.kubernetes.kubelet.hostname`

Kubernetes kubelet hostname override.

**Type:** `string`

**Default:**

```nix
config.networking.fqdnOrHostName
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/kubelet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/kubelet.nix)

## `services.kubernetes.kubelet.kubeconfig.caFile`

Kubelet certificate authority file used to connect to kube-apiserver.

**Type:** `null or absolute path`

**Default:**

```nix
config.services.kubernetes.caFile
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/kubelet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/kubelet.nix)

## `services.kubernetes.kubelet.kubeconfig.certFile`

Kubelet client certificate file used to connect to kube-apiserver.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/kubelet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/kubelet.nix)

## `services.kubernetes.kubelet.kubeconfig.keyFile`

Kubelet client key file used to connect to kube-apiserver.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/kubelet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/kubelet.nix)

## `services.kubernetes.kubelet.kubeconfig.server`

Kubelet kube-apiserver server address.

**Type:** `string`

**Declared in:** [nixos/modules/services/cluster/kubernetes/kubelet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/kubelet.nix)

## `services.kubernetes.kubelet.manifests`

List of manifests to bootstrap with kubelet (only pods can be created as manifest entry)

**Type:** `attribute set of (attribute set)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/kubelet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/kubelet.nix)

## `services.kubernetes.kubelet.nodeIp`

IP address of the node. If set, kubelet will use this IP address for the node.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/kubelet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/kubelet.nix)

## `services.kubernetes.kubelet.port`

Kubernetes kubelet info server listening port.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
10250
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/kubelet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/kubelet.nix)

## `services.kubernetes.kubelet.registerNode`

Whether to auto register kubelet with API server.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/kubelet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/kubelet.nix)

## `services.kubernetes.kubelet.seedDockerImages`

List of docker images to preload on system

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/kubelet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/kubelet.nix)

## `services.kubernetes.kubelet.taints`

Node taints (https://kubernetes.io/docs/concepts/configuration/assign-pod-node/).

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/kubelet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/kubelet.nix)

## `services.kubernetes.kubelet.taints.<name>.effect`

Effect of taint.

**Type:** `one of "NoSchedule", "PreferNoSchedule", "NoExecute"`

**Example:**

```nix
"NoSchedule"
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/kubelet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/kubelet.nix)

## `services.kubernetes.kubelet.taints.<name>.key`

Key of taint.

**Type:** `string`

**Default:**

Name of this submodule.

**Declared in:** [nixos/modules/services/cluster/kubernetes/kubelet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/kubelet.nix)

## `services.kubernetes.kubelet.taints.<name>.value`

Value of taint.

**Type:** `string`

**Declared in:** [nixos/modules/services/cluster/kubernetes/kubelet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/kubelet.nix)

## `services.kubernetes.kubelet.tlsCertFile`

File containing x509 Certificate for HTTPS.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/kubelet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/kubelet.nix)

## `services.kubernetes.kubelet.tlsKeyFile`

File containing x509 private key matching tlsCertFile.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/kubelet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/kubelet.nix)

## `services.kubernetes.kubelet.unschedulable`

Whether to set node taint to unschedulable=true as it is the case of node that has only master role.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/kubelet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/kubelet.nix)

## `services.kubernetes.kubelet.verbosity`

Optional glog verbosity level for logging statements. See <https://github.com/kubernetes/community/blob/master/contributors/devel/logging.md>

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/kubelet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/kubelet.nix)

## `services.kubernetes.lib`

Common functions for the kubernetes modules.

**Type:** `attribute set`

**Default:**

```nix
{
  mkCert = <function, args: {CN, action?, fields?, hosts?, name, privateKeyGroup?, privateKeyOwner?}>;
  mkKubeConfig = <function>;
  mkKubeConfigOptions = <function>;
}
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/default.nix)

## `services.kubernetes.masterAddress`

Clusterwide available network address or hostname for the kubernetes master server.

**Type:** `string`

**Example:**

```nix
"master.example.com"
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/default.nix)

## `services.kubernetes.path`

Packages added to the services' PATH environment variable. Both the bin and sbin subdirectories of each package are added.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/default.nix)

## `services.kubernetes.pki.enable`

Whether to enable easyCert issuer service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/pki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/pki.nix)

## `services.kubernetes.pki.caCertPathPrefix`

Path-prefrix for the CA-certificate to be used for cfssl signing. Suffixes ".pem" and "-key.pem" will be automatically appended for the public and private keys respectively.

**Type:** `string`

**Default:**

```nix
"${config.services.cfssl.dataDir}/ca"
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/pki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/pki.nix)

## `services.kubernetes.pki.caSpec`

Certificate specification for the auto-generated CAcert.

**Type:** `attribute set`

**Default:**

```nix
{
  CN = "kubernetes-cluster-ca";
  L = "auto-generated";
  O = "NixOS";
  OU = "services.kubernetes.pki.caSpec";
}
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/pki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/pki.nix)

## `services.kubernetes.pki.certs`

List of certificate specs to feed to cert generator.

**Type:** `attribute set`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/pki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/pki.nix)

## `services.kubernetes.pki.cfsslAPIExtraSANs`

Extra x509 Subject Alternative Names to be added to the cfssl API webserver TLS cert.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "subdomain.example.com"
]
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/pki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/pki.nix)

## `services.kubernetes.pki.etcClusterAdminKubeconfig`

Symlink a kubeconfig with cluster-admin privileges to environment path (/etc/\<path>).

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/pki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/pki.nix)

## `services.kubernetes.pki.genCfsslAPICerts`

Whether to automatically generate cfssl API webserver TLS cert and key, if they don't exist.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/pki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/pki.nix)

## `services.kubernetes.pki.genCfsslAPIToken`

Whether to automatically generate cfssl API-token secret, if they doesn't exist.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/pki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/pki.nix)

## `services.kubernetes.pki.genCfsslCACert`

Whether to automatically generate cfssl CA certificate and key, if they don't exist.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/pki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/pki.nix)

## `services.kubernetes.pki.pkiTrustOnBootstrap`

Whether to always trust remote cfssl server upon initial PKI bootstrap.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/pki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/pki.nix)

## `services.kubernetes.proxy.enable`

Whether to enable Kubernetes proxy.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/proxy.nix)

## `services.kubernetes.proxy.bindAddress`

Kubernetes proxy listening address.

**Type:** `string`

**Default:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/proxy.nix)

## `services.kubernetes.proxy.extraOpts`

Kubernetes proxy extra command line options.

**Type:** `strings concatenated with " "`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/proxy.nix)

## `services.kubernetes.proxy.featureGates`

Attribute set of feature gates.

**Type:** `attribute set of boolean`

**Default:**

```nix
config.services.kubernetes.featureGates
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/proxy.nix)

## `services.kubernetes.proxy.hostname`

Kubernetes proxy hostname override.

**Type:** `string`

**Default:**

```nix
config.networking.hostName
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/proxy.nix)

## `services.kubernetes.proxy.kubeconfig.caFile`

Kubernetes proxy certificate authority file used to connect to kube-apiserver.

**Type:** `null or absolute path`

**Default:**

```nix
config.services.kubernetes.caFile
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/proxy.nix)

## `services.kubernetes.proxy.kubeconfig.certFile`

Kubernetes proxy client certificate file used to connect to kube-apiserver.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/proxy.nix)

## `services.kubernetes.proxy.kubeconfig.keyFile`

Kubernetes proxy client key file used to connect to kube-apiserver.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/proxy.nix)

## `services.kubernetes.proxy.kubeconfig.server`

Kubernetes proxy kube-apiserver server address.

**Type:** `string`

**Declared in:** [nixos/modules/services/cluster/kubernetes/proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/proxy.nix)

## `services.kubernetes.proxy.verbosity`

Optional glog verbosity level for logging statements. See <https://github.com/kubernetes/community/blob/master/contributors/devel/logging.md>

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/proxy.nix)

## `services.kubernetes.roles`

Kubernetes role that this machine should take.

Master role will enable etcd, apiserver, scheduler, controller manager addon manager, flannel and proxy services. Node role will enable flannel, docker, kubelet and proxy services.

**Type:** `list of (one of "master", "node")`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/default.nix)

## `services.kubernetes.scheduler.enable`

Whether to enable Kubernetes scheduler.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/scheduler.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/scheduler.nix)

## `services.kubernetes.scheduler.address`

Kubernetes scheduler listening address.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/scheduler.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/scheduler.nix)

## `services.kubernetes.scheduler.extraOpts`

Kubernetes scheduler extra command line options.

**Type:** `strings concatenated with " "`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/scheduler.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/scheduler.nix)

## `services.kubernetes.scheduler.featureGates`

Attribute set of feature gates.

**Type:** `attribute set of boolean`

**Default:**

```nix
config.services.kubernetes.featureGates
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/scheduler.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/scheduler.nix)

## `services.kubernetes.scheduler.kubeconfig.caFile`

Kubernetes scheduler certificate authority file used to connect to kube-apiserver.

**Type:** `null or absolute path`

**Default:**

```nix
config.services.kubernetes.caFile
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/scheduler.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/scheduler.nix)

## `services.kubernetes.scheduler.kubeconfig.certFile`

Kubernetes scheduler client certificate file used to connect to kube-apiserver.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/scheduler.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/scheduler.nix)

## `services.kubernetes.scheduler.kubeconfig.keyFile`

Kubernetes scheduler client key file used to connect to kube-apiserver.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/scheduler.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/scheduler.nix)

## `services.kubernetes.scheduler.kubeconfig.server`

Kubernetes scheduler kube-apiserver server address.

**Type:** `string`

**Declared in:** [nixos/modules/services/cluster/kubernetes/scheduler.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/scheduler.nix)

## `services.kubernetes.scheduler.leaderElect`

Whether to start leader election before executing main loop.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/scheduler.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/scheduler.nix)

## `services.kubernetes.scheduler.port`

Kubernetes scheduler listening port.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
10251
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/scheduler.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/scheduler.nix)

## `services.kubernetes.scheduler.verbosity`

Optional glog verbosity level for logging statements. See <https://github.com/kubernetes/community/blob/master/contributors/devel/logging.md>

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/scheduler.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/scheduler.nix)

## `services.kubernetes.secretsPath`

Default location for kubernetes secrets. Not a store location.

**Type:** `absolute path`

**Default:**

```nix
config.services.kubernetes.dataDir + "/secrets"
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/default.nix)
