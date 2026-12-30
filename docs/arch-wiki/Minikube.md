---
title: "Minikube"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Minikube"
license: "GFDL-1.3-or-later"
categories: ["Virtualization"]
revision: 871024
updated: "2026-04-11"
---

# Minikube

[Minikube](https://minikube.sigs.k8s.io/docs/) lets you quickly setup a local Kubernetes cluster. It supports the use of Virtual Machines, containers and even bare metal as its driver.

## Installation

[Install](Help/Reading.md#installation-of-packages) [minikube](https://archlinux.org/packages/?name=minikube) or [minikube-git](https://aur.archlinux.org/packages/minikube-git/) (AUR) for those that prefer the latest development version.

## Usage

### QEMU

To use minikube with QEMU, the following packages are required:

- [minikube](https://archlinux.org/packages/?name=minikube)
- [libvirt](https://archlinux.org/packages/?name=libvirt)
- [qemu-desktop](https://archlinux.org/packages/?name=qemu-desktop)
- [dnsmasq](https://archlinux.org/packages/?name=dnsmasq)
- [iptables](https://archlinux.org/packages/?name=iptables)

Additionally the current user needs to be in the `libvirt` [user group](Users_and_groups.md#group-management).

[Start](Help/Reading.md#control-of-systemd-units) the `libvirtd.service` unit and check its [unit status](Help/Reading.md#control-of-systemd-units) for any issues.

Then set the kvm2 provider in minikube:

```
$ minikube config set driver kvm2
```

And start it:

```
$ minikube start
```

### Rootless Docker

See [Docker#Rootless Docker daemon](Docker.md#rootless-docker-daemon) for docker setup.

Configure [Internet sharing#Enable packet forwarding](Internet_sharing.md#enable-packet-forwarding) to allow outbound network requests from pods.

Start minikube:

```
$ minikube start --driver=docker --container-runtime=containerd
```

Test network:

```
$ kubectl run -it --rm --restart=Never --image alpine tmp -- sh
> ping 1.1.1.1
> ping ping.archlinux.org
> ping host.minikube.internal
```

### Rootless Podman

See [Podman#Rootless Podman](Podman.md#rootless-podman) for rootless Podman setup.

Configure minikube *before* starting it:

```
$ minikube config set rootless true
$ minikube config set driver podman
$ minikube config set container-runtime cri-o
```

Start minikube:

```
$ minikube start
```

## See also

- [Hello Minikube](https://kubernetes.io/docs/tutorials/hello-minikube/) – Kubernetes tutorial
