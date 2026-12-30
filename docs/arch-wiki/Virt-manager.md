---
title: "virt-manager"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Virt-manager"
license: "GFDL-1.3-or-later"
categories: ["Virtualization"]
revision: 886300
updated: "2026-09-26"
---

# virt-manager

> **This article or section needs expansion.** **Reason:** This article is missing detail, further expansion is highly appreciated. (Discuss in [Talk:Virt-manager](https://wiki.archlinux.org/title/Talk:Virt-manager))

[virt-manager](https://en.wikipedia.org/wiki/Virt-manager) is a graphical user front end for the [libvirt](Libvirt.md) library, which provides virtual machine management services. virt-manager interface makes it easy for the user to create, delete and manipulate virtual machines without going through the terminal.

virt-manager mainly supports [KVM](KVM.md) but it can work with other hypervisors, such as [Xen](Xen.md) and [LXC](Linux_Containers.md).

## Installation

First follow the [libvirt](Libvirt.md) or [LXC](Linux_Containers.md) pages and ensure you can create virtual machines, then [install](Help/Reading.md#installation-of-packages) the [virt-manager](https://archlinux.org/packages/?name=virt-manager) package. Install [QEMU](QEMU.md) if needed.

> **The factual accuracy of this article or section is disputed.** **Reason:** Is it really necessary to enable the service for LXC? Wouldn't socket activation suffice? (Discuss in [Talk:Virt-manager#Service vs Socket](https://wiki.archlinux.org/title/Talk:Virt-manager#Service_vs_Socket))

For a monolithic daemon setup: (deprecated in the "near future")

\- To use a LXC connection, [enable/start](Help/Reading.md#control-of-systemd-units) the `libvirtd.service` unit.

\- To use a QEMU connection, [enable/start](Help/Reading.md#control-of-systemd-units) the `libvirtd.socket` unit.

For a modular daemon setup:

\- To use a LXC connection, [enable/start](Help/Reading.md#control-of-systemd-units) the `virtlxcd.socket` unit. (Runs LXC guests in system mode only)

\- To use a QEMU connection, [enable/start](Help/Reading.md#control-of-systemd-units) the `virtqemud.socket` unit. (Either system or session mode)

Daemons from the modular version CANNOT be run at the same time as the [libvirtd](Libvirt.md) service. [Read more about virt daemons and operation modes](https://libvirt.org/daemons.html)

You can check the [unit status](Help/Reading.md#control-of-systemd-units) to make sure the service is running.

> **Note:** The domain [autostart](https://www.libvirt.org/manpages/virsh.html#autostart) feature requires `libvirtd.service` to be enabled.

## Configuration

### Basic configuration

Add yourself to the `libvirt` [user group](Users_and_groups.md#group-management).

It is also a good idea to ensure that any files/folders outside of virt-manager's default pool are owned by the `libvirt-qemu` group, otherwise [you might encounter permission errors](Libvirt/troubleshooting.md#virt-manager-error-virt-manager-doesnt-have-search-permissions) when accessing files outside of the default pool.

> **Note:**
> - If you forget to do this, then virt-manager will ask for permission to change these settings.
> - Also, virt-manager gives this error when connecting to a remote host as a user who is not a part of `libvirt`:
>   ```
>   authentication unavailable: no polkit agent available to authenticate action 'org.libvirt.unix.manage'
>   ```

## Tips and tricks

### Non root KVM without Socket

> **Note:** Enabling the [systemd](Systemd.md) socket overrides this, only do this if you don't want to enable the socket.

To use as a normal user without [root](Root.md), we need to configure KVM. This will also enable libvirt's [networking components.](Libvirt/management.md#networking)

Set the UNIX domain socket ownership to `libvirt` and the UNIX socket permission to read and write by changing the following:

`/etc/libvirt/libvirtd.conf`
```
...
unix_sock_group = 'libvirt'
...
unix_sock_rw_perms = '0770'
...
```

If you haven't already, add your user to the `libvirt` [user group](Users_and_groups.md#group-management).

Add your user to `/etc/libvirt/qemu.conf`. Otherwise, QEMU will give a `permission denied` error when trying to access local drives.

> **The factual accuracy of this article or section is disputed.** **Reason:** Couldn't one just change the user? Is it a requirement to change the group as well? (Discuss in [Talk:Virt-manager#User and group setup](https://wiki.archlinux.org/title/Talk:Virt-manager#User_and_group_setup))

Search for `user = "libvirt-qemu"` or `group = "libvirt-qemu"`, uncomment both entries and change `libvirt-qemu` to your user name or ID. Once edited it should look something like this:

`/etc/libvirt/qemu.conf`
```
# Some examples of valid values are:
#
#       user = "qemu"   # A user named "qemu"
#       user = "+0"     # Super user (uid=0)
#       user = "100"    # A user named "100" or a user with uid=100
#
user = "username"

# The group for QEMU processes run by the system instance. It can be
# specified in a similar way to user.
group = "username"
```

Upon opening Virt-Manager, it will default to the system variant (root) of the QEMU connection. This can be changed to the user connection by going to: *File* > *Add Connection*. Now select `QEMU/KVM User session` as the hypervisor and click OK. This will now auto-connect to the user session. You can now disconnect and remove the system connection if desired.

### Networking

> **Note:**
> - The virt-manager article focuses on using virt-manager and libvirt in **user session**, which has limited networking capabilities (see [libvirt FAQ](https://wiki.libvirt.org/FAQ.html#what-is-the-difference-between-qemu-system-and-qemu-session-which-one-should-i-use) for details). There are more networking possibilities when using the system variant (root).
> - Also look at [Libvirt#Networking](Libvirt/management.md#networking) in case of networking issues.

To use a network bridge in user session it has to be setup in `libvirt` system administration first.

For this the `libvirt` [daemon](Libvirt/configuration.md#daemon) must be running.

When it is started successfully, the system variant (root) of the QEMU connection can be opened in virt-manager. Setup the bridge with the desired settings in the networking tab there.

To be able to use the bridge in a user session virtual machine, setup the [qemu-bridge-helper](QEMU/networking.md#bridged-networking-using-qemu-bridge-helper) according to your bridge setup.

After that the bridge can be used at a virtual network that runs in virt-manager user session.

#### Creating a Virtual Interface

Go to *Edit* > *Connection Details* > *Add*

The following options are available:

- NAT
- Routed
- Open
- Isolated
- SR-IOV Pool

You can read further details in [libvirt's documentation](https://libvirt.org/formatnetwork.html#example-configuration).

##### NAT

NAT routes the VM over the same IP as the host. This option is available in the *Show hardware* > *NIC* and usually does not need any additional configuration.

##### Bridged

Bridged mode acts as if the VM is its own client in the network. In virt-manager you must select an interface for it.

This functionality is different from VirtualBox and VMware, where the interface is automatically selected. In order to use Bridged you should create a [virtual interface](Virt-manager.md#creating-a-virtual-interface) with NAT.

It is possible to use your own interface, but that might require additional configuration.

##### Host-Only

A host-only configuration only permits network operations between host and guest.

This option doesn't exist for virt-manager. Instead you must use a bridge connected to a virtual isolated network. See [#Creating a Virtual Interface](Virt-manager.md#creating-a-virtual-interface)

### 3D acceleration

virtio is a paravirtual 3D graphics driver. To enable basic 3D acceleration:

1. Go to a virtual machine's setting page.
2. Click on the "Add Hardware" button > *Video* > select the "Model" as "Virtio". Then remove any other "Video" virtual hardware (within the sidebar).
3. Go to "Display Spice" and set "Listen Type" to "None". Also tick the "OpenGL" checkbox and select the appropriate renderer.
4. Click on "Video Virtio" and tick "3D Acceleration".

You can use *glxgears* from the [mesa-utils](https://archlinux.org/packages/?name=mesa-utils) package to test the 3D graphics. `glxgears -info` displays OpenGL renderer info in the console.

## Troubleshooting

### No network connectivity with QEMU/KVM

[Change this setting](Libvirt/management.md#using-iptables). See [\[1\]](https://bbs.archlinux.org/viewtopic.php?id=291898).

## See also

- [Project homepage](https://virt-manager.org)
- [Project repository](https://github.com/virt-manager/virt-manager)
- [Spice drivers (graphics)](https://www.spice-space.org/download.html)
- [VirtIO Windows drivers](https://github.com/virtio-win/virtio-win-pkg-scripts/blob/master/README.md)
