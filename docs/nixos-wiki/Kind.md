---
title: "Kind"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Kind"
license: "MIT"
updated: "2025-12-27"
revision: 29245
categories: ["Server"]
---

# Kind

[Kind](https://kind.sigs.k8s.io/) (Kubernetes in Docker) is a tool for running local [Kubernetes](Kubernetes.md) clusters using [Docker](Docker.md) containers as nodes. It is commonly used for development, testing, and CI environments.

## Installation

Kind is available in nixpkgs:

`/etc/nixos/configuration.nix`
```nix
  environment.systemPackages = with pkgs; [
    kind
    kubectl
  ];
```

## Container runtime configuration

Enable [Docker](Docker.md) in the NixOS Configuration:

`/etc/nixos/configuration.nix`
```nix
  virtualisation.docker.enable = true;
  users.users.<username>.extraGroups = [ "docker" ];
```

Log out and back in for group membership to take effect.

> **Note:** Running Docker in rootless mode may cause permission issues.

## Managing clusters

To create a default cluster:

```console
$ kind create cluster
```

This creates a single node Kubernetes cluster running inside a Docker container.

To list existing Kind clusters:

```console
$ kind get clusters
```

To delete the cluster:

```console
$ kind delete cluster
```

## See Also

- [Kubernetes](Kubernetes.md)
- [Docker](Docker.md)
- [k3s](K3s.md)

\[\[Category:Container\]
