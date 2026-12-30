---
title: "services.kubernetes.apiserver"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.kubernetes.apiserver"
license: "MIT"
options: 36
part_of: "services/kubernetes.md"
---

# services.kubernetes.apiserver

## `services.kubernetes.apiserver.enable`

Whether to enable Kubernetes apiserver.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/apiserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/apiserver.nix)

## `services.kubernetes.apiserver.enableAdmissionPlugins`

Kubernetes admission control plugins to enable. See <https://kubernetes.io/docs/admin/admission-controllers/>

**Type:** `list of string`

**Default:**

```nix
[
  "NamespaceLifecycle"
  "LimitRanger"
  "ServiceAccount"
  "ResourceQuota"
  "DefaultStorageClass"
  "DefaultTolerationSeconds"
  "NodeRestriction"
]
```

**Example:**

```nix
[
  "NamespaceLifecycle"
  "NamespaceExists"
  "LimitRanger"
  "SecurityContextDeny"
  "ServiceAccount"
  "ResourceQuota"
  "PodSecurityPolicy"
  "NodeRestriction"
  "DefaultStorageClass"
]
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/apiserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/apiserver.nix)

## `services.kubernetes.apiserver.advertiseAddress`

Kubernetes apiserver IP address on which to advertise the apiserver to members of the cluster. This address must be reachable by the rest of the cluster.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/apiserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/apiserver.nix)

## `services.kubernetes.apiserver.allowPrivileged`

Whether to allow privileged containers on Kubernetes.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/apiserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/apiserver.nix)

## `services.kubernetes.apiserver.apiAudiences`

Kubernetes apiserver ServiceAccount issuer.

**Type:** `string`

**Default:**

```nix
"api,https://kubernetes.default.svc"
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/apiserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/apiserver.nix)

## `services.kubernetes.apiserver.authorizationMode`

Kubernetes apiserver authorization mode (AlwaysAllow/AlwaysDeny/ABAC/Webhook/RBAC/Node). See <https://kubernetes.io/docs/reference/access-authn-authz/authorization/>

**Type:** `list of (one of "AlwaysAllow", "AlwaysDeny", "ABAC", "Webhook", "RBAC", "Node")`

**Default:**

```nix
[
  "RBAC"
  "Node"
]
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/apiserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/apiserver.nix)

## `services.kubernetes.apiserver.authorizationPolicy`

Kubernetes apiserver authorization policy file. See <https://kubernetes.io/docs/reference/access-authn-authz/authorization/>

**Type:** `list of (attribute set)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/apiserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/apiserver.nix)

## `services.kubernetes.apiserver.basicAuthFile`

Kubernetes apiserver basic authentication file. See <https://kubernetes.io/docs/reference/access-authn-authz/authentication>

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/apiserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/apiserver.nix)

## `services.kubernetes.apiserver.bindAddress`

The IP address on which to listen for the --secure-port port. The associated interface(s) must be reachable by the rest of the cluster, and by CLI/web clients.

**Type:** `string`

**Default:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/apiserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/apiserver.nix)

## `services.kubernetes.apiserver.clientCaFile`

Kubernetes apiserver CA file for client auth.

**Type:** `null or absolute path`

**Default:**

```nix
config.services.kubernetes.caFile
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/apiserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/apiserver.nix)

## `services.kubernetes.apiserver.disableAdmissionPlugins`

Kubernetes admission control plugins to disable. See <https://kubernetes.io/docs/admin/admission-controllers/>

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/apiserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/apiserver.nix)

## `services.kubernetes.apiserver.etcd.caFile`

Etcd ca file.

**Type:** `null or absolute path`

**Default:**

```nix
config.services.kubernetes.caFile
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/apiserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/apiserver.nix)

## `services.kubernetes.apiserver.etcd.certFile`

Etcd cert file.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/apiserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/apiserver.nix)

## `services.kubernetes.apiserver.etcd.keyFile`

Etcd key file.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/apiserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/apiserver.nix)

## `services.kubernetes.apiserver.etcd.servers`

List of etcd servers.

**Type:** `list of string`

**Default:**

```nix
[
  "http://127.0.0.1:2379"
]
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/apiserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/apiserver.nix)

## `services.kubernetes.apiserver.extraOpts`

Kubernetes apiserver extra command line options.

**Type:** `strings concatenated with " "`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/apiserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/apiserver.nix)

## `services.kubernetes.apiserver.extraSANs`

Extra x509 Subject Alternative Names to be added to the kubernetes apiserver tls cert.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/apiserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/apiserver.nix)

## `services.kubernetes.apiserver.featureGates`

Attribute set of feature gates.

**Type:** `attribute set of boolean`

**Default:**

```nix
config.services.kubernetes.featureGates
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/apiserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/apiserver.nix)

## `services.kubernetes.apiserver.kubeletClientCaFile`

Path to a cert file for connecting to kubelet.

**Type:** `null or absolute path`

**Default:**

```nix
config.services.kubernetes.caFile
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/apiserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/apiserver.nix)

## `services.kubernetes.apiserver.kubeletClientCertFile`

Client certificate to use for connections to kubelet.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/apiserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/apiserver.nix)

## `services.kubernetes.apiserver.kubeletClientKeyFile`

Key to use for connections to kubelet.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/apiserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/apiserver.nix)

## `services.kubernetes.apiserver.preferredAddressTypes`

List of the preferred NodeAddressTypes to use for kubelet connections.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/apiserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/apiserver.nix)

## `services.kubernetes.apiserver.proxyClientCertFile`

Client certificate to use for connections to proxy.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/apiserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/apiserver.nix)

## `services.kubernetes.apiserver.proxyClientKeyFile`

Key to use for connections to proxy.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/apiserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/apiserver.nix)

## `services.kubernetes.apiserver.runtimeConfig`

Api runtime configuration. See <https://kubernetes.io/docs/tasks/administer-cluster/cluster-management/>

**Type:** `string`

**Default:**

```nix
"authentication.k8s.io/v1beta1=true"
```

**Example:**

```nix
"api/all=false,api/v1=true"
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/apiserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/apiserver.nix)

## `services.kubernetes.apiserver.securePort`

Kubernetes apiserver secure port.

**Type:** `signed integer`

**Default:**

```nix
6443
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/apiserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/apiserver.nix)

## `services.kubernetes.apiserver.serviceAccountIssuer`

Kubernetes apiserver ServiceAccount issuer.

**Type:** `string`

**Default:**

```nix
"https://kubernetes.default.svc"
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/apiserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/apiserver.nix)

## `services.kubernetes.apiserver.serviceAccountKeyFile`

File containing PEM-encoded x509 RSA or ECDSA private or public keys, used to verify ServiceAccount tokens. The specified file can contain multiple keys, and the flag can be specified multiple times with different files. If unspecified, --tls-private-key-file is used. Must be specified when --service-account-signing-key is provided

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/cluster/kubernetes/apiserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/apiserver.nix)

## `services.kubernetes.apiserver.serviceAccountSigningKeyFile`

Path to the file that contains the current private key of the service account token issuer. The issuer will sign issued ID tokens with this private key.

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/cluster/kubernetes/apiserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/apiserver.nix)

## `services.kubernetes.apiserver.serviceClusterIpRange`

A CIDR notation IP range from which to assign service cluster IPs. This must not overlap with any IP ranges assigned to nodes for pods.

**Type:** `string`

**Default:**

```nix
"10.0.0.0/24"
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/apiserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/apiserver.nix)

## `services.kubernetes.apiserver.storageBackend`

Kubernetes apiserver storage backend.

**Type:** `one of "etcd2", "etcd3"`

**Default:**

```nix
"etcd3"
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/apiserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/apiserver.nix)

## `services.kubernetes.apiserver.tlsCertFile`

Kubernetes apiserver certificate file.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/apiserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/apiserver.nix)

## `services.kubernetes.apiserver.tlsKeyFile`

Kubernetes apiserver private key file.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/apiserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/apiserver.nix)

## `services.kubernetes.apiserver.tokenAuthFile`

Kubernetes apiserver token authentication file. See <https://kubernetes.io/docs/reference/access-authn-authz/authentication>

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/apiserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/apiserver.nix)

## `services.kubernetes.apiserver.verbosity`

Optional glog verbosity level for logging statements. See <https://github.com/kubernetes/community/blob/master/contributors/devel/logging.md>

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/apiserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/apiserver.nix)

## `services.kubernetes.apiserver.webhookConfig`

Kubernetes apiserver Webhook config file. It uses the kubeconfig file format. See <https://kubernetes.io/docs/reference/access-authn-authz/webhook/>

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/cluster/kubernetes/apiserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/kubernetes/apiserver.nix)
