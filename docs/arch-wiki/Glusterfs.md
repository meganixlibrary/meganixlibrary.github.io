---
title: "Glusterfs"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Glusterfs"
license: "GFDL-1.3-or-later"
aliases: ["GlusterFS"]
categories: ["Clustered file systems", "Distributed computing"]
revision: 789693
updated: "2023-10-10"
---

# Glusterfs

**Related articles**

- [Ceph](Ceph.md)

[Glusterfs](https://www.gluster.org/) is a scalable network [filesystem](File_systems.md).

## Installation

[Install](Help/Reading.md#installation-of-packages) the package [glusterfs](https://archlinux.org/packages/?name=glusterfs).

## Configuration

Glusterfs can be setup to run in many different configurations depending operating needs, including distributed and replicated. For the example below, a two node replicated server is being created, with nodes gluster1 and gluster2 each have two disks, one containing the OS (`sda`), the other to be shared by glusterfs (`sdb`). Unless stated, all setup is carried on gluster1:

- [Start/enable](Help/Reading.md#control-of-systemd-units) `glusterd.service` on both servers.

- Connect the servers

```
 # gluster peer probe gluster2
```

- Partition and format the glusterfs drive on both servers
  - The upstream advises creating a single partition and formatting this as [XFS](XFS.md)

- On both servers automount the drives by [appending](Help/Reading.md#append-add-create-edit) `/etc/fstab` to include the following line, where `/dev/sdXY` is the appropriate device (e.g., `/dev/sdb1`).

`/etc/fstab`
```
/dev/sdXY /export/sdXY xfs defaults 0 0
```

- On both servers [mount](File_systems.md#mount-a-file-system) the drives. Then create a *brick*:

```
 # mkdir -p /export/sdXY/brick
```

- Enable replication on primary server

```
 # gluster volume create gv0 replica 2 gluster1.mydomain.net:/export/sdb1/brick gluster2.mydomain.net:/export/sdb1/brick
```

- Ensure volume is created correctly

```
 # gluster volume info
```

- Start volume

```
 # gluster volume start gv0
```

- Mount the volume

```
 # mkdir -p /mnt/glusterClientMount
 # mount -t glusterfs gluster1:/gv0 /mnt/glusterClientMount
```

## Automount gluster volume on boot

To mount a gluster volume on boot, systemd needs to wait for both the network, and the `glusterd` service to be started. You can specify the following fstab options to do this:

`/etc/fstab`
```
localhost:/gv0 /mnt/glusterClientMount glusterfs defaults,_netdev,x-systemd.requires=glusterd.service,x-systemd.automount 0 0
```

## See also

- [Official glusterfs installation guide](https://docs.gluster.org/en/latest/Install-Guide/Overview/)
- [Blog covering the setup of Glusterfs on Arch Linux](https://blog.bastelfreak.de/2016/05/short-tip-setup-glusterfs-share-on-arch-linux/)
