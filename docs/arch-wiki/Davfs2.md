---
title: "davfs2"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Davfs2"
license: "GFDL-1.3-or-later"
categories: ["File systems", "WebDAV"]
revision: 871168
updated: "2026-04-13"
---

# davfs2

**Related articles**

- [WebDAV](WebDAV.md)

[davfs2](https://savannah.nongnu.org/projects/davfs2) is a Linux file system driver that allows to [mount](File_systems.md#mount-a-file-system) a [WebDAV](WebDAV.md) resource. WebDAV is an extension to HTTP/1.1 that allows remote collaborative authoring of Web resources.

## Installing davfs2

[Install](Help/Reading.md#installation-of-packages) the [davfs2](https://archlinux.org/packages/?name=davfs2) package.

## Mount WebDAV-resource

### Configuration and mount options

There is a system wide **configuration** file `/etc/davfs2/davfs2.conf` and a user configuration file `~/.davfs2/davfs2.conf`. The latter is read in addition to the system configuration when invoked by an ordinary user and takes precedence. There are general, WebDAV related, cache related and debugging options. All the available options and their syntax can be found in [davfs2.conf(5)](https://man.archlinux.org/man/davfs2.conf.5).

There are also **mount options** used to define if needed the path of the configuration file, the owner and group of the filesystem and some other options related to file access. The list of recognised options can be obtained with the following command:

```
$ mount.davfs -h
```

Also see [mount.davfs(8)](https://man.archlinux.org/man/mount.davfs.8) for description and options.

### Using command-line

To mount a WebDAV-resource use `mount`, not `mount.davfs` directly.

```
# mount -t davfs http(s)://address:<port>/path /mount/point
```

> **Note:** Ordinary users can mount a davfs2 file system if they are a member of the group *dav_group* defined in /etc/davfs2/davfs2.conf (by default *network*), and if the mountpoint is defined in /etc/fstab. An example for the /etc/fstab line is available in mount.davfs man page.

### Using systemd

To use [systemd mounting](Systemd.md#systemdmount---mounting):

`/etc/systemd/system/mnt-webdav-service.mount`
```
[Unit]
Description=Mount WebDAV Service
After=network-online.target
Wants=network-online.target

[Mount]
What=http(s)://address:<port>/path
Where=/mnt/webdav/service
Options=uid=1000,file_mode=0664,dir_mode=2775,grpid
Type=davfs
TimeoutSec=15

[Install]
WantedBy=multi-user.target
```

You can create a systemd automount unit to set a timeout

`/etc/systemd/system/mnt-webdav-service.automount`
```
[Unit]
Description=Mount WebDAV Service

[Automount]
Where=/mnt/webdav/service
TimeoutIdleSec=300

[Install]
WantedBy=remote-fs.target
```

See [Fstab#Automount with systemd](Fstab.md#automount-with-systemd) for more tips and tricks when using systemd mount units.

### Using fstab

To define how the webdav resource should be mounted into the filesystem, [append](Help/Reading.md#append-add-create-edit) an [fstab](Fstab.md) entry under the following format:

`/etc/fstab`
```
https://webdav.example/path /mnt/webdav davfs rw,user,uid=username,noauto 0 0
```

where *username* is the owner of the mounted file system. It may be a numeric ID or a user name and only *root* can mount a uid different from the mounting user. `_netdev` mount option could be used to automount network drives.

## Tips and tricks

### Storing credentials

Create a secrets file to store credentials for a WebDAV-service using `~/.davfs2/secrets` for *user*, and `/etc/davfs2/secrets` for *root*:

`/etc/davfs2/secrets`
```
https://webdav.example/path davusername davpassword
```

Make sure the *secrets file* contains the correct [permissions](File_permissions_and_attributes.md), for *root* mounting:

```
# chmod 600 /etc/davfs2/secrets
# chown root:root /etc/davfs2/secrets
```

And for *user* mounting:

```
$ chmod 600 ~/.davfs2/secrets
```

## Troubleshooting

### Creating/copying files not possible and/or freezes

If creating/copying files is not possible and/or freezes occur, edit the [configuration and mount options](Davfs2.md#configuration-and-mount-options) to use `use_locks 0` as option. Default for this parameter is `1` which locks files on the server when they are opened for writing.

### Password in secrets file

Be careful for special characters in passwords such as `\` and `"`. Escape them with `\`.

### Network is online but domain lookup fails

Sometimes `network-online.target` is reached but the domain of your WebDAV server still cannot be found: you can wait until the name lookup succeeds manually.

First, you need to set up [using fstab](Davfs2.md#using-fstab). Then, for 15 seconds we test if we can reach the server with ping and only try to mount once successful:

`/etc/systemd/system/mnt-webdav-service.service`
```
[Unit]
Description=Mount WebDAV Service
After=network-online.target
Wants=network-online.target

[Service]
Type=oneshot
ExecStart=bash -c 'for i in {1..15}; do if ping -c 1 mywebdav.server.url; then mount /path/to/mountpoint; break; else sleep 1; fi; done'
ExecStop=umount /path/to/mountpoint
RemainAfterExit=true

[Install]
WantedBy=default.target
```

This is better used as [user unit](Systemd/User.md).

### Error 'different mount options in /etc/fstab' when mounting a webdav resource

This happens when:

1. the webdav resource and a mountpoint for it has been set in /etc/fstab
2. the mountpoint has been passed as an argument to 'mount' command (even if the mountpoint is the same as in /etc/fstab)

Fix: do not pass a mountpoint when mounting, so that the value specified in /etc/fstab is used. For example:

```
$ mount -t davfs https://mywebdav mymountpoint # incorrect
different mount options in /etc/fstab
$ mount -t davfs https://mywebdav # correct
```

## See also

- <https://web.archive.org/web/20241003074749/https://ajclarkson.co.uk/blog/auto-mount-webdav-raspberry-pi/>
