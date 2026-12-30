---
title: "services.rke2"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.rke2"
license: "MIT"
options: 46
---

# services.rke2

## `services.rke2.enable`

Whether to enable rke2.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/cluster/rancher/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/rancher/default.nix)

## `services.rke2.package`

The rke2 package to use.

**Type:** `package`

**Default:**

```nix
pkgs.rke2
```

**Declared in:** [nixos/modules/services/cluster/rancher/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/rancher/default.nix)

## `services.rke2.agentToken`

The rke2 token agents can use to connect to the server. This option only makes sense on server nodes (`role = server`).

**WARNING**: This option will expose your token unencrypted in the world-readable nix store. If this is undesired use the tokenFile option instead.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/cluster/rancher/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/rancher/default.nix)

## `services.rke2.agentTokenFile`

File path containing the rke2 token agents can use to connect to the server. This option only makes sense on server nodes (`role = server`).

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/cluster/rancher/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/rancher/default.nix)

## `services.rke2.autoDeployCharts`

Auto deploying Helm charts that are installed by the rke2 Helm controller. Avoid using attribute names that are also used in the [`services.rke2.manifests`](#servicesrke2manifests) and [`services.rke2.charts`](#servicesrke2charts) options. Manifests with the same name will override auto deploying charts with the same name. This option only makes sense on server nodes (`role = server`). See the [rke2 Helm documentation](https://docs.rke2.io/helm) for further information.

**WARNING**: If you have multiple server nodes, and set this option on more than one server, it is your responsibility to ensure that files stay in sync across those nodes. AddOn content is not synced between nodes, and rke2 cannot guarantee correct behavior if different servers attempt to deploy conflicting manifests.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  harbor = {
    name = "harbor";
    repo = "https://helm.goharbor.io";
    version = "1.14.0";
    hash = "sha256-fMP7q1MIbvzPGS9My91vbQ1d3OJMjwc+o8YE/BXZaYU=";
    values = {
      existingSecretAdminPassword = "harbor-admin";
      expose = {
        tls = {
          enabled = true;
          certSource = "secret";
          secret.secretName = "my-tls-secret";
        };
        ingress = {
          hosts.core = "example.com";
          className = "nginx";
        };
      };
    };
  };
  nginx = {
    repo = "oci://registry-1.docker.io/bitnamicharts/nginx";
    version = "20.0.0";
    hash = "sha256-sy+tzB+i9jIl/tqOMzzuhVhTU4EZVsoSBtPznxF/36c=";
  };
  custom-chart = {
    package = ../charts/my-chart.tgz;
    values = ../values/my-values.yaml;
    extraFieldDefinitions = {
      spec.timeout = "60s";
    };
  };
}
```

**Declared in:** [nixos/modules/services/cluster/rancher/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/rancher/default.nix)

## `services.rke2.autoDeployCharts.<name>.enable`

Whether to enable the installation of this Helm chart. Note that setting this option to `false` will not uninstall the chart from the cluster, if it was previously installed. Please use the the `--disable` flag or `.skip` files to delete/disable Helm charts, as mentioned in the [docs](https://docs.k3s.io/installation/packaged-components#disabling-manifests).

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [nixos/modules/services/cluster/rancher/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/rancher/default.nix)

## `services.rke2.autoDeployCharts.<name>.package`

The packaged Helm chart. Overwrites the options `repo`, `name`, `version` and `hash` in case of conflicts.

**Type:** `absolute path or package`

**Example:**

```nix
../my-helm-chart.tgz
```

**Declared in:** [nixos/modules/services/cluster/rancher/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/rancher/default.nix)

## `services.rke2.autoDeployCharts.<name>.createNamespace`

Whether to create the target namespace if not present.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/cluster/rancher/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/rancher/default.nix)

## `services.rke2.autoDeployCharts.<name>.extraDeploy`

List of extra Kubernetes manifests to deploy with this Helm chart.

**Type:** `list of (absolute path or (attribute set))`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  ../manifests/my-extra-deployment.yaml
  {
    apiVersion = "v1";
    kind = "Service";
    metadata = {
      name = "app-service";
    };
    spec = {
      selector = {
        "app.kubernetes.io/name" = "MyApp";
      };
      ports = [
        {
          name = "name-of-service-port";
          protocol = "TCP";
          port = 80;
          targetPort = "http-web-svc";
        }
      ];
    };
  }
];
```

**Declared in:** [nixos/modules/services/cluster/rancher/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/rancher/default.nix)

## `services.rke2.autoDeployCharts.<name>.extraFieldDefinitions`

Extra HelmChart field definitions that are merged with the rest of the HelmChart custom resource. This can be used to set advanced fields or to overwrite generated fields. See <https://docs.rke2.io/helm#helmchart-field-definitions> for possible fields.

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  spec = {
    backOffLimit = 3;
    bootstrap = true;
    helmVersion = "v2";
    jobImage = "custom-helm-controller:v0.0.1";
  };
}
```

**Declared in:** [nixos/modules/services/cluster/rancher/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/rancher/default.nix)

## `services.rke2.autoDeployCharts.<name>.hash`

The hash of the packaged Helm chart. Only has an effect if `package` is not set. The Helm chart is fetched during build time and placed as a `.tgz` archive on the filesystem.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"sha256-ej+vpPNdiOoXsaj1jyRpWLisJgWo8EqX+Z5VbpSjsPA="
```

**Declared in:** [nixos/modules/services/cluster/rancher/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/rancher/default.nix)

## `services.rke2.autoDeployCharts.<name>.name`

The name of the Helm chart. Only has an effect if `package` is not set. The Helm chart is fetched during build time and placed as a `.tgz` archive on the filesystem.

**Type:** `non-empty string`

**Example:**

```nix
"ingress-nginx"
```

**Declared in:** [nixos/modules/services/cluster/rancher/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/rancher/default.nix)

## `services.rke2.autoDeployCharts.<name>.repo`

The repo of the Helm chart. Only has an effect if `package` is not set. The Helm chart is fetched during build time and placed as a `.tgz` archive on the filesystem.

**Type:** `non-empty string`

**Example:**

```nix
"https://kubernetes.github.io/ingress-nginx"
```

**Declared in:** [nixos/modules/services/cluster/rancher/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/rancher/default.nix)

## `services.rke2.autoDeployCharts.<name>.targetNamespace`

The namespace in which the Helm chart gets installed.

**Type:** `non-empty string`

**Default:**

```nix
"default"
```

**Example:**

```nix
"kube-system"
```

**Declared in:** [nixos/modules/services/cluster/rancher/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/rancher/default.nix)

## `services.rke2.autoDeployCharts.<name>.values`

Override default chart values via Nix expressions. This is equivalent to setting values in a `values.yaml` file.

**WARNING**: The values (including secrets!) specified here are exposed unencrypted in the world-readable nix store.

**Type:** `absolute path or (attribute set)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  hostName = "my-host";
  replicaCount = 3;
  server = {
    name = "nginx";
    port = 80;
  };
}
```

**Declared in:** [nixos/modules/services/cluster/rancher/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/rancher/default.nix)

## `services.rke2.autoDeployCharts.<name>.version`

The version of the Helm chart. Only has an effect if `package` is not set. The Helm chart is fetched during build time and placed as a `.tgz` archive on the filesystem.

**Type:** `non-empty string`

**Example:**

```nix
"4.7.0"
```

**Declared in:** [nixos/modules/services/cluster/rancher/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/rancher/default.nix)

## `services.rke2.charts`

Packaged Helm charts that are linked to `/var/lib/rancher/rke2/server/static/charts` before rke2 starts. The attribute name will be used as the link target (relative to `/var/lib/rancher/rke2/server/static/charts`). The specified charts will only be placed on the file system and made available via port 9345 on server nodes. See the [`services.rke2.autoDeployCharts`](#servicesrke2autodeploycharts) option and the [rke2 Helm controller docs](https://docs.rke2.io/helm#using-the-helm-controller) to deploy Helm charts. This option only makes sense on server nodes (`role = server`).

**Type:** `attribute set of (absolute path or package)`

**Default:**

```nix
{ }
```

**Example:**

```nix
nginx = ../charts/my-nginx-chart.tgz;
redis = ../charts/my-redis-chart.tgz;
```

**Declared in:** [nixos/modules/services/cluster/rancher/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/rancher/default.nix)

## `services.rke2.cisHardening`

Enable CIS Hardening for RKE2.

The OS-level configuration options required to pass the CIS benchmark are enabled by default. This option only creates the `etcd` user and group, and passes the `--profile=cis` flag to RKE2.

Learn more about [CIS Hardening for RKE2](https://docs.rke2.io/security/hardening_guide).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/cluster/rancher/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/rancher/default.nix)

## `services.rke2.cni`

CNI plugins to deploy, one of `none`, `calico`, `canal`, `cilium` or `flannel`.

All CNI plugins get installed via a helm chart after the main components are up and running and can be [customized by modifying the helm chart options](https://docs.rke2.io/helm).

[Learn more about RKE2 and CNI plugins](https://docs.rke2.io/networking/basic_network_options)

> **WARNING**: Flannel support in RKE2 is currently experimental.

**Type:** `null or one of "none", "canal", "cilium", "calico", "flannel"`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/cluster/rancher/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/rancher/default.nix)

## `services.rke2.configPath`

File path containing the rke2 YAML config. This is useful when the config is generated (for example on boot).

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/cluster/rancher/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/rancher/default.nix)

## `services.rke2.containerdConfigTemplate`

Config template for containerd, to be placed at `/var/lib/rancher/rke2/agent/etc/containerd/config.toml.tmpl`. rke2 renders this template as containerd's legacy version 2 configuration and ignores it when [`services.rke2.containerdConfigTemplateV3`](#servicesrke2containerdconfigtemplatev3) is set. See the docs on [configuring containerd](https://docs.rke2.io/advanced#configuring-containerd).

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
# Base config
{{ template "base" . }}

# Add a custom runtime
[plugins."io.containerd.grpc.v1.cri".containerd.runtimes."custom"]
  runtime_type = "io.containerd.runc.v2"
[plugins."io.containerd.grpc.v1.cri".containerd.runtimes."custom".options]
  BinaryName = "/path/to/custom-container-runtime"
```

**Declared in:** [nixos/modules/services/cluster/rancher/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/rancher/default.nix)

## `services.rke2.containerdConfigTemplateV3`

Config template for containerd in its version 3 configuration format, to be placed at `/var/lib/rancher/rke2/agent/etc/containerd/config-v3.toml.tmpl`. rke2 uses this template instead of [`services.rke2.containerdConfigTemplate`](#servicesrke2containerdconfigtemplate) when both are set. See the docs on [configuring containerd](https://docs.rke2.io/advanced#configuring-containerd).

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
# Base config
{{ template "base" . }}

# Add a custom runtime
[plugins.'io.containerd.cri.v1.runtime'.containerd.runtimes.custom]
  runtime_type = "io.containerd.runc.v2"
[plugins.'io.containerd.cri.v1.runtime'.containerd.runtimes.custom.options]
  BinaryName = "/path/to/custom-container-runtime"
```

**Declared in:** [nixos/modules/services/cluster/rancher/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/rancher/default.nix)

## `services.rke2.disable`

Disable default components, see the [RKE2 documentation](https://docs.rke2.io/install/packaged_components#using-the---disable-flag).

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/cluster/rancher/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/rancher/default.nix)

## `services.rke2.environmentFile`

File path containing environment variables for configuring the rke2 service in the format of an EnvironmentFile. See [`systemd.exec(5)`](https://www.freedesktop.org/software/systemd/man/systemd.exec.html).

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/cluster/rancher/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/rancher/default.nix)

## `services.rke2.extraFlags`

Extra flags to pass to the rke2 command.

**Type:** `string or list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--etcd-expose-metrics"
  "--cluster-cidr 10.24.0.0/16"
]
```

**Declared in:** [nixos/modules/services/cluster/rancher/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/rancher/default.nix)

## `services.rke2.extraKubeProxyConfig`

Extra configuration to add to the kube-proxy's configuration file. The subset of the kube-proxy's configuration that can be configured via a file is defined by the [KubeProxyConfiguration](https://kubernetes.io/docs/reference/config-api/kube-proxy-config.v1alpha1/) struct. Note that the kubeconfig param will be overriden by `clientConnection.kubeconfig`, so you must set the `clientConnection.kubeconfig` option if you want to use `extraKubeProxyConfig`.

**Type:** `attribute set of anything`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  clientConnection = {
    kubeconfig = "/var/lib/rancher/rke2/agent/kubeproxy.kubeconfig";
  };
  mode = "nftables";
}
```

**Declared in:** [nixos/modules/services/cluster/rancher/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/rancher/default.nix)

## `services.rke2.extraKubeletConfig`

Extra configuration to add to the kubelet's configuration file. The subset of the kubelet's configuration that can be configured via a file is defined by the [KubeletConfiguration](https://kubernetes.io/docs/reference/config-api/kubelet-config.v1beta1/) struct. See the [documentation](https://kubernetes.io/docs/tasks/administer-cluster/kubelet-config-file/) for further information.

**Type:** `attribute set of anything`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  containerLogMaxSize = "5Mi";
  memoryThrottlingFactor = 0.69;
  podsPerCore = 3;
}
```

**Declared in:** [nixos/modules/services/cluster/rancher/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/rancher/default.nix)

## `services.rke2.gracefulNodeShutdown.enable`

Whether to enable graceful node shutdowns where the kubelet attempts to detect node system shutdown and terminates pods running on the node. See the [documentation](https://kubernetes.io/docs/concepts/cluster-administration/node-shutdown/#graceful-node-shutdown) for further information. .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/cluster/rancher/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/rancher/default.nix)

## `services.rke2.gracefulNodeShutdown.shutdownGracePeriod`

Specifies the total duration that the node should delay the shutdown by. This is the total grace period for pod termination for both regular and critical pods.

**Type:** `non-empty string`

**Default:**

```nix
"30s"
```

**Example:**

```nix
"1m30s"
```

**Declared in:** [nixos/modules/services/cluster/rancher/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/rancher/default.nix)

## `services.rke2.gracefulNodeShutdown.shutdownGracePeriodCriticalPods`

Specifies the duration used to terminate critical pods during a node shutdown. This should be less than `shutdownGracePeriod`.

**Type:** `non-empty string`

**Default:**

```nix
"10s"
```

**Example:**

```nix
"15s"
```

**Declared in:** [nixos/modules/services/cluster/rancher/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/rancher/default.nix)

## `services.rke2.images`

List of derivations that provide container images. All images are linked into `/var/lib/rancher/rke2/agent/images/nixos/` before rke2 starts and are consequently imported by the rke2 agent. Consider importing the rke2 core and CNI image archives of the rke2 package in use, if you want to pre-provision this node with all rke2 container images. For a full list of available airgap images, check the [source](https://github.com/NixOS/nixpkgs/blob/c8a1939887ee6e5f5aae29ce97321c0d83165f7d/pkgs/applications/networking/cluster/rke2/1_32/images-versions.json). of the rke2 package in use.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  (pkgs.dockerTools.pullImage {
    imageName = "docker.io/bitnami/keycloak";
    imageDigest = "sha256:714dfadc66a8e3adea6609bda350345bd3711657b7ef3cf2e8015b526bac2d6b";
    hash = "sha256-IM2BLZ0EdKIZcRWOtuFY9TogZJXCpKtPZnMnPsGlq0Y=";
    finalImageTag = "21.1.2-debian-11-r0";
  })

  config.services.rke2.package.images-core-linux-amd64-tar-zst
  config.services.rke2.package.images-canal-linux-amd64-tar-zst
]
```

**Declared in:** [nixos/modules/services/cluster/rancher/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/rancher/default.nix)

## `services.rke2.manifests`

Auto-deploying manifests that are linked to `/var/lib/rancher/rke2/server/manifests` before rke2 starts. Note that deleting manifest files will not remove or otherwise modify the resources it created. Please use the the `--disable` flag or `.skip` files to delete/disable AddOns, as mentioned in the [docs](https://docs.k3s.io/installation/packaged-components#disabling-manifests). This option only makes sense on server nodes (`role = server`). Read the [auto-deploying manifests docs](https://docs.k3s.io/installation/packaged-components#auto-deploying-manifests-addons) for further information.

**WARNING**: If you have multiple server nodes, and set this option on more than one server, it is your responsibility to ensure that files stay in sync across those nodes. AddOn content is not synced between nodes, and rke2 cannot guarantee correct behavior if different servers attempt to deploy conflicting manifests.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  deployment.source = ../manifests/deployment.yaml;
  my-service = {
    enable = false;
    target = "app-service.yaml";
    content = {
      apiVersion = "v1";
      kind = "Service";
      metadata = {
        name = "app-service";
      };
      spec = {
        selector = {
          "app.kubernetes.io/name" = "MyApp";
        };
        ports = [
          {
            name = "name-of-service-port";
            protocol = "TCP";
            port = 80;
            targetPort = "http-web-svc";
          }
        ];
      };
    };
  };

  nginx.content = [
    {
      apiVersion = "v1";
      kind = "Pod";
      metadata = {
        name = "nginx";
        labels = {
          "app.kubernetes.io/name" = "MyApp";
        };
      };
      spec = {
        containers = [
          {
            name = "nginx";
            image = "nginx:1.14.2";
            ports = [
              {
                containerPort = 80;
                name = "http-web-svc";
              }
            ];
          }
        ];
      };
    }
    {
      apiVersion = "v1";
      kind = "Service";
      metadata = {
        name = "nginx-service";
      };
      spec = {
        selector = {
          "app.kubernetes.io/name" = "MyApp";
        };
        ports = [
          {
            name = "name-of-service-port";
            protocol = "TCP";
            port = 80;
            targetPort = "http-web-svc";
          }
        ];
      };
    }
  ];
};
```

**Declared in:** [nixos/modules/services/cluster/rancher/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/rancher/default.nix)

## `services.rke2.manifests.<name>.enable`

Whether this manifest file should be generated.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/cluster/rancher/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/rancher/default.nix)

## `services.rke2.manifests.<name>.content`

Content of the manifest file. A single attribute set will generate a single document YAML file. A list of attribute sets will generate multiple documents separated by `---` in a single YAML file.

**Type:** `null or (attribute set) or list of (attribute set)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/cluster/rancher/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/rancher/default.nix)

## `services.rke2.manifests.<name>.source`

Path of the source `.yaml` file.

**Type:** `absolute path`

**Example:**

```nix
./manifests/app.yaml
```

**Declared in:** [nixos/modules/services/cluster/rancher/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/rancher/default.nix)

## `services.rke2.manifests.<name>.target`

Name of the symlink (relative to `/var/lib/rancher/rke2/server/manifests`). Defaults to the attribute name.

**Type:** `non-empty string`

**Example:**

```nix
"manifest.yaml"
```

**Declared in:** [nixos/modules/services/cluster/rancher/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/rancher/default.nix)

## `services.rke2.nodeExternalIP`

IPv4/IPv6 external addresses to advertise for node.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/cluster/rancher/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/rancher/default.nix)

## `services.rke2.nodeIP`

IPv4/IPv6 addresses to advertise for node.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/cluster/rancher/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/rancher/default.nix)

## `services.rke2.nodeLabel`

Registering and starting kubelet with set of labels.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/cluster/rancher/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/rancher/default.nix)

## `services.rke2.nodeName`

Node name.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/cluster/rancher/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/rancher/default.nix)

## `services.rke2.nodeTaint`

Registering kubelet with set of taints.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/cluster/rancher/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/rancher/default.nix)

## `services.rke2.role`

Whether rke2 should run as a server or agent.

If it's a server:

- By default it also runs workloads as an agent.
- All options can be set.

If it's an agent:

- `serverAddr` is required.
- `token` or `tokenFile` is required.
- `agentToken`, `agentTokenFile`, `disable` and `cni` should not be set.

**Type:** `one of "server", "agent"`

**Default:**

```nix
"server"
```

**Declared in:** [nixos/modules/services/cluster/rancher/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/rancher/default.nix)

## `services.rke2.selinux`

Enable SELinux in containerd.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/cluster/rancher/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/rancher/default.nix)

## `services.rke2.serverAddr`

The rke2 server to connect to, used to join a cluster.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"https://10.0.0.10:6443"
```

**Declared in:** [nixos/modules/services/cluster/rancher/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/rancher/default.nix)

## `services.rke2.token`

The rke2 token to use when connecting to a server.

**WARNING**: This option will expose your token unencrypted in the world-readable nix store. If this is undesired use the tokenFile option instead.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/cluster/rancher/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/rancher/default.nix)

## `services.rke2.tokenFile`

File path containing the rke2 token to use when connecting to a server.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/cluster/rancher/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/cluster/rancher/default.nix)
