---
title: "services.locate"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.locate"
license: "MIT"
options: 9
---

# services.locate

## `services.locate.enable`

If enabled, NixOS will periodically update the database of files used by the `locate` command.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/misc/locate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/misc/locate.nix)

## `services.locate.package`

The plocate package to use.

**Type:** `package`

**Default:**

```nix
pkgs.plocate
```

**Example:**

```nix
mlocate
```

**Declared in:** [nixos/modules/misc/locate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/misc/locate.nix)

## `services.locate.extraFlags`

Extra flags to pass to `updatedb`.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/misc/locate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/misc/locate.nix)

## `services.locate.interval`

Update the locate database at this interval. Updates by default at 2:15 AM every day.

The format is described in [`systemd.time(7)`](https://www.freedesktop.org/software/systemd/man/systemd.time.html).

To disable automatic updates, set to `"never"` and run `updatedb` manually.

**Type:** `string`

**Default:**

```nix
"02:15"
```

**Example:**

```nix
"hourly"
```

**Declared in:** [nixos/modules/misc/locate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/misc/locate.nix)

## `services.locate.output`

The database file to build.

When using plocate, this is also compiled in as the default database of `updatedb` and `locate`.

**Type:** `absolute path not in the Nix store`

**Default:**

```nix
"/var/cache/locatedb"
```

**Declared in:** [nixos/modules/misc/locate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/misc/locate.nix)

## `services.locate.pruneBindMounts`

Whether not to index bind mounts

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/misc/locate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/misc/locate.nix)

## `services.locate.pruneFS`

Which filesystem types to exclude from indexing

**Type:** `list of string`

**Default:**

```nix
[
  "afs"
  "anon_inodefs"
  "auto"
  "autofs"
  "bdev"
  "binfmt"
  "binfmt_misc"
  "ceph"
  "cgroup"
  "cgroup2"
  "cifs"
  "coda"
  "configfs"
  "cramfs"
  "cpuset"
  "curlftpfs"
  "debugfs"
  "devfs"
  "devpts"
  "devtmpfs"
  "eventpollfs"
  "exofs"
  "futexfs"
  "ftpfs"
  "fuse"
  "fusectl"
  "fusesmb"
  "fuse.ceph"
  "fuse.glusterfs"
  "fuse.gvfsd-fuse"
  "fuse.mfs"
  "fuse.rclone"
  "fuse.rozofs"
  "fuse.sshfs"
  "gfs"
  "gfs2"
  "hostfs"
  "hugetlbfs"
  "inotifyfs"
  "iso9660"
  "jffs2"
  "lustre"
  "lustre_lite"
  "misc"
  "mfs"
  "mqueue"
  "ncpfs"
  "nfs"
  "NFS"
  "nfs4"
  "nfsd"
  "nnpfs"
  "ocfs"
  "ocfs2"
  "pipefs"
  "proc"
  "ramfs"
  "rpc_pipefs"
  "securityfs"
  "selinuxfs"
  "sfs"
  "shfs"
  "smbfs"
  "sockfs"
  "spufs"
  "sshfs"
  "subfs"
  "supermount"
  "sysfs"
  "tmpfs"
  "tracefs"
  "ubifs"
  "udev"
  "udf"
  "usbfs"
  "vboxsf"
  "vperfctrfs"
]
```

**Declared in:** [nixos/modules/misc/locate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/misc/locate.nix)

## `services.locate.pruneNames`

Directory components which should exclude paths containing them from indexing

**Type:** `list of string`

**Default:**

`[ ".bzr" ".cache" ".git" ".hg" ".svn" ]`, if\
supported by the locate implementation (i.e. mlocate or plocate).

**Declared in:** [nixos/modules/misc/locate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/misc/locate.nix)

## `services.locate.prunePaths`

Which paths to exclude from indexing

**Type:** `list of absolute path`

**Default:**

```nix
[
  "/tmp"
  "/var/tmp"
  "/var/cache"
  "/var/lock"
  "/var/run"
  "/var/spool"
  "/nix/store"
  "/nix/var/log/nix"
]
```

**Declared in:** [nixos/modules/misc/locate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/misc/locate.nix)
