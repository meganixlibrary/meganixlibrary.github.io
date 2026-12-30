---
title: "libvirt: Management"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Libvirt#Management"
license: "GFDL-1.3-or-later"
aliases: ["Libvirtd"]
categories: ["Virtualization"]
revision: 887425
updated: "2026-10-09"
part_of: "Libvirt.md"
---

# libvirt: Management

Libvirt management is done mostly with three tools: [virt-manager](https://archlinux.org/packages/?name=virt-manager) (GUI), *virsh*, and *guestfish* (which is part of [libguestfs](https://archlinux.org/packages/?name=libguestfs)).

> **Tip:** To specify a default hypervisor connection, set its URI in the `LIBVIRT_DEFAULT_URI` [environment variable](../Environment_variables.md) [\[3\]](https://libvirt.org/uri.html#specifying-uris-to-virsh-virt-manager-and-virt-install). By default, libvirt uses `qemu:///session` for regular users and `qemu:///system` for root.

## virsh

The *virsh* program is for managing guest *domains* (virtual machines) and works well for scripting, virtualization administration. Though most virsh commands require root privileges to run due to the communication channels used to talk to the hypervisor, typical management, creation, and running of domains (like that done with VirtualBox) can be done as a regular user.

The *virsh* program includes an interactive terminal that can be entered if no commands are passed (options are allowed though): `virsh`. The interactive terminal has support for tab completion.

From the command line:

```
$ virsh [option] <command> [argument]...
```

From the interactive terminal:

```
virsh # <command> [argument]...
```

Help is available:

```
$ virsh help [option*] or [group-keyword*]
```

## Storage pools

A pool is a location where storage *volumes* can be kept. What libvirt defines as *volumes* others may define as "virtual disks" or "virtual machine images". Pool locations may be a directory, a network filesystem, or partition (this includes a [LVM](../LVM.md)). Pools can be toggled active or inactive and allocated for space.

On the *system*-level, `/var/lib/libvirt/images/` will be activated by default; on a user-*session*, `virt-manager` creates `$XDG_DATA_HOME/images`.

Print active and inactive storage pools:

```
$ virsh pool-list --all
```

### Create a new pool using virsh

If one wanted to *add* a storage pool, here are examples of the command form, adding a directory, and adding a LVM volume:

```
$ virsh pool-define-as name type [source-host] [source-path] [source-dev] [source-name] [<target>] [--source-format format]
$ virsh pool-define-as poolname dir - - - - /home/username/.local/libvirt/images
$ virsh pool-define-as poolname fs - -  /dev/vg0/images - mntpoint
```

The above command defines the information for the pool, to build it:

```
$ virsh pool-build     poolname
$ virsh pool-start     poolname
$ virsh pool-autostart poolname
```

To remove it:

```
$ virsh pool-undefine  poolname
```

> **Warning:** The pool-create and pool-create-as commands create a **transient** pool (and possibly also create its target directory, depending on pool type). A transient pool does not survive reboots (although its created directory does). In order to create a **persistent** pool that survives reboots, use the pool-define or pool-define-as commands as detailed above.

> **Tip:** For LVM storage pools:
> - It is a good practice to dedicate a volume group to the storage pool only.
> - Choose a LVM volume group that differs from the pool name, otherwise when the storage pool is deleted the LVM group will be too.

### Create a new pool using virt-manager

First, connect to a hypervisor (e.g. QEMU/KVM *system*, or user-*session*). Then, right-click on a connection and select *Details*; select the *Storage* tab, push the *+* button on the lower-left, and follow the wizard.

## Storage volumes

Once the pool has been created, volumes can be created inside the pool. *If building a new domain (virtual machine), this step can be skipped as a volume can be created in the domain creation process.*

### Create a new volume with virsh

Create volume, list volumes, resize, and delete:

```
$ virsh vol-create-as      poolname volumename 10GiB --format aw|bochs|raw|qcow|qcow2|vmdk
$ virsh vol-upload  --pool poolname volumename volumepath
$ virsh vol-list           poolname
$ virsh vol-resize  --pool poolname volumename 12GiB
$ virsh vol-delete  --pool poolname volumename
$ virsh vol-dumpxml --pool poolname volumename  # for details.
```

## Domains

Virtual machines are called *domains*. If working from the command line, use `virsh` to list, create, pause, shutdown domains, etc. `virt-viewer` can be used to view domains started with `virsh`. Creation of domains is typically done either graphically with `virt-manager` or with `virt-install` (a command line program installed as part of the [virt-install](https://archlinux.org/packages/?name=virt-install) package).

Creating a new domain typically involves using some installation media, such as an `.iso` from the storage pool or an optical drive.

Print active and inactive domains:

```
# virsh list --all
```

> **Note:** [SELinux](../SELinux.md) has a built-in exemption for libvirt that allows volumes in `/var/lib/libvirt/images/` to be accessed. If using SELinux and there are issues with the volumes, ensure that volumes are in that directory, or ensure that other storage pools are correctly labeled.

### Create a new domain using virt-install

For an extremely detailed domain (virtual machine) setup, it is easier to [#Create a new domain using virt-manager](management.md#create-a-new-domain-using-virt-manager). However, basics can easily be done with `virt-install` and still run quite well. Minimum specifications are `--name`, `--memory`, guest storage (`--disk`, `--filesystem`, or `--nodisks`), and an install method (generally an `.iso` or CD). See [virt-install(1)](https://man.archlinux.org/man/virt-install.1) for more details and information about unlisted options.

Arch Linux install (two GiB, qcow2 format volume create; user-networking):

```
$ virt-install  \
  --name arch-linux_testing \
  --memory 1024             \
  --vcpus=2,maxvcpus=4      \
  --cpu host-model                \
  --cdrom $HOME/Downloads/arch-linux_install.iso \
  --osinfo detect=on,name=archlinux \
  --disk size=2,format=qcow2  \
  --network user            \
  --virt-type kvm
```

Fedora testing (Xen hypervisor, non-default pool, do not originally view):

```
$ virt-install  \
  --connect xen:///     \
  --name fedora-testing \
  --memory 2048         \
  --vcpus=2             \
  --cpu=host-model            \
  --cdrom /tmp/fedora20_x84-64.iso      \
  --os-type=linux --os-variant=fedora20 \
  --disk pool=testing,size=4            \
  --network bridge=br0                  \
  --graphics=vnc                        \
  --noautoconsole
$ virt-viewer --connect xen:/// fedora-testing
```

Windows:

```
$ virt-install \
  --name=windows7           \
  --memory 2048             \
  --cdrom /dev/sr0          \
  --os-variant=win7         \
  --disk /mnt/storage/domains/windows7.qcow2,size=20GiB \
  --network network=vm-net  \
  --graphics spice
```

> **Tip:** Run `osinfo-query --fields=name,short-id,version os` to get argument for `--os-variant`; this will help define some specifications for the domain. However, `--memory` and `--disk` will need to be entered; one can look within the appropriate `/usr/share/osinfo/os/version.xml` if needing these specifications. After installing, it will likely be preferable to install the [Spice Guest Tools](https://www.spice-space.org/download.html) that include the [VirtIO drivers](https://access.redhat.com/documentation/en-US/Red_Hat_Enterprise_Linux/6/html/Virtualization_Host_Configuration_and_Guest_Installation_Guide/form-Virtualization_Host_Configuration_and_Guest_Installation_Guide-Para_virtualized_drivers-Mounting_the_image_with_virt_manager.html). For a Windows VirtIO network driver there is also [virtio-win](https://aur.archlinux.org/packages/virtio-win/) (AUR). These drivers are referenced by a `<model type='virtio' />` in the guest's `.xml` configuration section for the device. A bit more information can also be found on the [QEMU article](../QEMU/using-virtio-drivers.md#preparing-a-windows-guest).

Import existing volume:

```
$ virt-install  \
  --name demo  \
  --memory 512 \
  --disk /home/user/VMs/mydisk.img \
  --import
```

### Create a new domain using virt-manager

First, connect to the hypervisor (e.g. QEMU/KVM *system* or user *session*), right click on a connection and select *New*, and follow the wizard.

- On the *fourth step*, de-selecting *Allocate entire disk now* will make setup quicker and can save disk space in the interim; *however*, it may cause volume fragmentation over time.
- On the *fifth step*, open *Advanced options* and make sure that *Virt Type* is set to *kvm* (this is usually the preferred method). If additional hardware setup is required, select the *Customize configuration before install* option.

### Manage a domain

Start a domain:

```
$ virsh start domain
$ virt-viewer --connect qemu:///session domain
```

Gracefully attempt to shutdown a domain; force off a domain:

```
$ virsh shutdown domain
$ virsh destroy  domain
```

Autostart domain on libvirtd start:

```
$ virsh autostart domain
$ virsh autostart domain --disable
```

Shutdown domain on host shutdown:

Running domains can be automatically suspended/shutdown at host shutdown using the `libvirt-guests.service` systemd service. This same service will resume/startup the suspended/shutdown domain automatically at host startup. See [libvirt-guests(8)](https://man.archlinux.org/man/libvirt-guests.8) for details and service options.

Edit a domain's XML configuration:

```
$ virsh edit domain
```

To know more about XML configurations read the [XML format](https://libvirt.org/format.html) section of the libvirt wiki.

> **Note:** Virtual Machines started directly by QEMU are not manageable by libvirt tools.

### Windows requirements

Recent Windows client and server versions have specific requirements for a machine. From Windows 11 onwards, it is necessary to configure the domain for [UEFI](../Unified_Extensible_Firmware_Interface.md) mode, as it does not support BIOS mode. Windows Server can still be installed in a non-UEFI environment; it is however recommended by Microsoft to use UEFI mode at least for Windows Server 2022 and newer. See [#UEFI support](uefi-support.md) for how to achieve this.

Additionally, Windows 11 requires a [Trusted Platform Module](../Trusted_Platform_Module.md) to be provided to the domain. Again, for Windows Server this is still optional, but recommended. Please note that TPM version 1.2 is not supported from Windows 11 onwards, and the domain has to be set up with a TPM version 2.0. A TPM emulator can be used, as described in [#TPM support](tpm-support.md).

Lastly, Windows recommends using [Secure Boot](../Unified_Extensible_Firmware_Interface/Secure_Boot.md), and libvirt can provide an adequate environment. See [#UEFI support](uefi-support.md) and [KVM#Secure Boot](../KVM.md#secure-boot) to view how to enroll the Microsoft keys in the firmware storage of the domain with [virt-firmware](https://archlinux.org/packages/?name=virt-firmware). Alternatively, [this guide](https://superuser.com/a/1662432) can be used to achieve the same thing manually. Secure Boot is not a strict requirement though, and this can be deployed after the domain has been installed as well.

Recent Windows versions, especially Windows 11 and Windows Server 2025, ship a security feature called [Virtualization-based security (VBS)](https://learn.microsoft.com/en-us/windows-hardware/design/device-experiences/oem-vbs). This technology uses hardware virtualization itself to isolate parts of the kernel. It is possible to run Windows with VBS in a libvirt domain using QEMU/KVM if nested virtualization is available for a domain, see [#Nested virtualization](tips-and-tricks.md#nested-virtualization) for how to enable it.

## Networking

### Virtual networks

Virtual networks are used to connect domains to either internal or external networks. The bridge device is used to define the virtual network. Additionally, the forwarding mode is used to define the internal or external networks a domain is able to reach.

#### Forwarding modes

Some common forwarding modes are listed below:

| Mode | Description |
|---|---|
| Bridge | The virtual network is connected to the same network segment as the host. |
| NAT | The virtual network uses the host's networking stack, uses NAT, and inbound connections are restricted. |
| Routed | The virtual network uses the host's networking stack, and inbound connections are restricted. |
| Open | The virtual network uses the host's networking stack. |
| Isolated | No other networks are reachable from the virtual network. |

### Using iptables

If [iptables](../Iptables.md) is to be used and **not** [nftables](../Nftables.md), it is necessary to specify this accordingly in the configuration file.

For example:

`/etc/libvirt/network.conf`
```
# default: #firewall_backend = "nftables"
firewall_backend = "iptables"
```

### Retrieving a domain IP address

If using the `default` network and addresses are assigned using DHCP:

```
$ virsh net-dhcp-leases default
```

If the domain is using the `qemu-guest-agent`:

```
$ virsh domifaddr --source agent domain
```

### Using nftables

When using network type NAT in combination with a simple nftables firewall, you may need to allow forwarding to/from the virtual network interface, and allow DNS/DHCP requests for DHCP clients from the virtual network interface to the host.

The relevant sections of `nftables.conf` are below:

`/etc/nftables.conf`
```
# ...
table inet filter {
  chain input {
    type filter hook input priority filter
    policy drop
    # ...
    iifname virbr0 udp dport {53, 67} accept comment "allow VM dhcp/dns requests to host"
    # ...
  }

  chain forward {
    type filter hook forward priority filter
    policy drop
    
    iifname virbr0 accept
    oifname virbr0 accept
  }
}
```

### Adding an IPv6 address

When adding an IPv6 address through any of the configuration tools, you will likely receive the following error:

```
Check the host setup: enabling IPv6 forwarding with RA routes without accept_ra set to 2 is likely to cause routes loss. Interfaces to look at: eth0
```

Fix this by running the following command (replace `eth0` with the name of your physical interface):

```
# sysctl net.ipv6.conf.eth0.accept_ra=2
```

### Port forwarding to domains

Details on how to do this can be found in the libvirt [NAT forwarding](https://wiki.libvirt.org/Networking.html#forwarding-incoming-connections) documentation.

> **Warning:** If using the *NAT* network type, incoming connections will be prohibited. It is therefore recommended to use the *route* or *open* network types.

## Snapshots

Snapshots take the disk, memory, and device state of a domain at a point-of-time, and save it for future use. They have many uses, from saving a "clean" copy of an OS image to saving a domain's state before a potentially destructive operation. Snapshots are identified with a unique name.

Snapshots are saved within the volume itself and the volume must be the format: qcow2 or raw. Snapshots use deltas in order not to take as much space as a full copy would.

### Create a snapshot

> **This article or section is out of date.** **Reason:** Some of this data appears to be dated. (Discuss in [Talk:Libvirt](https://wiki.archlinux.org/title/Talk:Libvirt))

Once a snapshot is taken it is saved as a new block device and the original snapshot is taken offline. Snapshots can be chosen from and also merged into another (even without shutting down the domain).

Print a running domain's volumes (running domains can be printed with `virsh list`):

`# virsh domblklist domain`
```
 Target     Source
 ------------------------------------------------
 vda        /vms/domain.img
```

To see a volume's physical properties:

`# qemu-img info /vms/domain.img`
```
 image: /vms/domain.img
 file format: qcow2
 virtual size: 50G (53687091200 bytes)
 disk size: 2.1G
 cluster_size: 65536
```

Create a disk-only snapshot (the option `--atomic` will prevent the volume from being modified if snapshot creation fails):

```
# virsh snapshot-create-as domain snapshot1 --disk-only --atomic
```

List snapshots:

`# virsh snapshot-list domain`
```
 Name                 Creation Time             State
 ------------------------------------------------------------
 snapshot1           2012-10-21 17:12:57 -0700 disk-snapshot
```

One can then copy the original image with `cp --sparse=true` or `rsync -S` and then merge the original back into snapshot:

```
# virsh blockpull --domain domain --path /vms/domain.snapshot1
```

`domain.snapshot1` becomes a new volume. After this is done the original volume (`domain.img` and snapshot metadata can be deleted. The `virsh blockcommit` would work opposite to `blockpull` but it seems to be currently under development (including `snapshot-revert feature`, scheduled to be released sometime next year.

## Other management

List virtual machines in the system mode:

```
$ virsh --connect qemu:///system list --all
```

Connect to a non-default hypervisor:

```
$ virsh --connect xen:///
virsh # uri
xen:///
```

Connect to a QEMU hypervisor over SSH; and the same with logging:

```
$ virsh --connect qemu+ssh://username@host/system
$ LIBVIRT_DEBUG=1 virsh --connect qemu+ssh://username@host/system
```

Connect a graphic console over SSH:

```
$ virt-viewer  --connect qemu+ssh://username@host/system domain
$ virt-manager --connect qemu+ssh://username@host/system domain
```

> **Note:** If you are having problems connecting to a remote RHEL server (or anything other than Arch, really), try the two workarounds mentioned in [FS#30748](https://bugs.archlinux.org/task/30748) and [FS#22068](https://bugs.archlinux.org/task/22068).

Connect to the system's VirtualBox hypervisor (*VirtualBox support in libvirt is not stable yet and may cause `libvirtd` to crash*):

```
$ virsh --connect vbox:///system
```

List and dump network configuration:

```
$ virsh -c qemu:///system net-list --all
$ virsh -c qemu:///system net-dumpxml default
```
