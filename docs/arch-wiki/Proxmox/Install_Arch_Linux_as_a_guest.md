---
title: "Proxmox/Install Arch Linux as a guest"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Proxmox/Install_Arch_Linux_as_a_guest"
license: "GFDL-1.3-or-later"
categories: ["Installation process", "Hypervisors"]
revision: 881165
updated: "2026-07-10"
---

# Proxmox/Install Arch Linux as a guest

**Related articles**

- [Category:Hypervisors](../Category/Hypervisors.md)
- [Moving an existing install into (or out of) a virtual machine](../Moving_an_existing_install_into_(or_out_of)_a_virtual_machine.md)
- [Arch Linux on a VPS](https://wiki.archlinux.org/title/Arch_Linux_on_a_VPS)

[Proxmox](https://www.proxmox.com/en/) Virtual Environment also known as Proxmox VE is an open-source [hypervisor](https://en.wikipedia.org/wiki/Hypervisor) used to run operating systems in a special environment, called a virtual machine, on top of the existing operating system. It comes with a WebUI interface.

This article is about installing Arch Linux in Proxmox.

## Virtual machine installation

To create a virtual machine, first you need to upload an image to Proxmox. This can be done by going to one of the storage entries in the GUI, like `local`, and selecting `ISO Images`.

After this is done you can create a virtual machine either by clicking on the blue `Create VM` button and going through the installer or running the following command:

```
qm create 100 --memory 8192 --cdrom local:iso/archlinux-2025.08.01-x86_64.iso --net0 virtio,bridge=vmbr0 --scsi0 local-lvm:32 --start
```

Available install images can be listed with

```
pvesm list local
```

## Container installation

First a container template should be downloaded

```
pveam update
pveam available
pveam download local archlinux-base_20240911-1_amd64.tar.zst
```

These can also be downloaded through <http://download.proxmox.com/images/system/> and placed in `/var/lib/vz/template/cache`

Then a container can be created from the template either by clicking on the blue `Create CT` button and going through the installer or running the following command:

```
pct create 100 local:vztmpl/archlinux-base_20240911-1_amd64.tar.zst --rootfs local-lvm:4 --memory 8192 --net0 name=eth0,bridge=vmbr0,ip=dhcp --features nesting=1
```

Once configured, a template can be created out of the container which can then be cloned

```
pct template 100
pct clone 100 101 --hostname cloned_name
```

## Installation using Arch Linux cloud image and Cloud-init

See [Arch Linux on a VPS#Official Arch Linux cloud image](https://wiki.archlinux.org/title/Arch_Linux_on_a_VPS#Official_Arch_Linux_cloud_image).
