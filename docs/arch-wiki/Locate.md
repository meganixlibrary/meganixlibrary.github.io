---
title: "locate"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Locate"
license: "GFDL-1.3-or-later"
categories: ["Search"]
revision: 869152
updated: "2026-03-15"
---

# locate

**Related articles**

- [find](Core_utilities.md#essentials)
- [Core utilities](Core_utilities.md)
- [List of applications/Utilities#File searching](List_of_applications/Utilities/files.md#file-searching)

*locate* is a common Unix tool for quickly finding files by name. It offers speed improvements over the [find](Core_utilities.md#essentials) tool by searching a pre-constructed database file, rather than the [filesystem](File_systems.md) directly. The downside of this approach is that changes made since the construction of the database file cannot be detected by `locate`. This problem can be minimised by scheduled database updates.

Over time, alternative implementations have replaced one another, from *slocate* (secure locate) that only showed files accessible to the user, to [mlocate](https://pagure.io/mlocate) (merging locate) that merges databases at each update (which offers a performance speedup since it can skip previously examined files). The most recent iteration is [plocate](https://plocate.sesse.net/) (posting locate), which is based on [posting lists](https://en.wikipedia.org/wiki/Inverted_index), consuming the database ahead of time, thus making a much faster (and smaller) index out of it.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [plocate](https://archlinux.org/packages/?name=plocate) package.

While the [GNU findutils](https://www.gnu.org/software/findutils/) also include a *locate* implementation, Arch's [findutils](https://archlinux.org/packages/?name=findutils) package does not.

## Usage

Before [plocate(1)](https://man.archlinux.org/man/plocate.1) can be used, the database will need to be created, this is done with the [updatedb(8)](https://man.archlinux.org/man/updatedb.8) command, which (as the name suggests) updates the database.

[plocate](https://archlinux.org/packages/?name=plocate) contains a `plocate-updatedb.timer` unit, which invokes a database update each day and is enabled upon installation. [Start](Help/Reading.md#control-of-systemd-units) it manually if you want to use it before reboot. You can also manually run *updatedb* as root at any time.

To save time, *updatedb* can be (and by default is) configured to ignore certain filesystems and paths by editing `/etc/updatedb.conf`. [updatedb.conf(5)](https://man.archlinux.org/man/updatedb.conf.5) describes the semantics of this file. It is worth noting that among the paths ignored in the default configuration (`PRUNEPATHS`) are `/media` and `/mnt`, so *locate* may not discover files on external devices.

## Troubleshooting

### Btrfs

The default configuration prevents [Btrfs](Btrfs.md) filesystems from being included in the results. To allow including btrfs mountpoints, add:

`/etc/updatedb.conf`
```
PRUNE_BIND_MOUNTS = "no"
```

Note of course that this also means other bind mountpoints also will be included. If you need to exclude these mountpoints, the `PRUNEPATHS` setting in the same configuration file can be used.

## See also

- [How locate works and rewrite it in one minute](https://jvns.ca/blog/2015/03/05/how-the-locate-command-works-and-lets-rewrite-it-in-one-minute/)
