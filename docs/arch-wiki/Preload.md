---
title: "Preload"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Preload"
license: "GFDL-1.3-or-later"
categories: ["System administration"]
revision: 739545
updated: "2022-07-30"
---

# Preload

Preloading is the action of putting and keeping target files into the RAM. The benefit is that preloaded applications start more quickly because reading from the RAM is always quicker than from the hard drive. However, part of your RAM will be dedicated to this task, but no more than if you kept the application open. Therefore preloading is best used with large and often-used applications like Firefox and LibreOffice.

## Go-preload

*gopreload* is a small daemon created in the [Gentoo forum](https://forums.gentoo.org/viewtopic-t-622085-highlight-preload.html).

### Installation

[Install](Help/Reading.md#installation-of-packages) [gopreload-git](https://aur.archlinux.org/packages/gopreload-git/) (AUR). To use it, first run this command in a terminal for each program you want to preload at boot:

```
# gopreload-prepare program
```

For regular users, take ownership of `/usr/share/gopreload/enabled` and `/usr/share/gopreload/disabled`:

```
# chown username:users /usr/share/gopreload/enabled /usr/share/gopreload/disabled
```

and then gopreload each program you want to preload:

```
$ gopreload-prepare program
```

Then, as instructed, press `Enter` when the program is fully loaded. This will add a list of files needed by the program in `/usr/share/gopreload/enabled`. To load all lists at boot, [enable](Help/Reading.md#control-of-systemd-units) the systemd service file `gopreload.service`.

To disable the loading of a program, remove the appropriate list in `/usr/share/gopreload/enabled` or move it to `/usr/share/gopreload/disabled`.

It is advised to run *gopreload-prepare* after system upgrades to refresh the file lists. For the task, the following batch tool come handy:

```
# gopreload-batch-refresh.sh
```

Just let it run without using the system.

### Configuration

The configuration file is located in `/etc/gopreload.conf`

## Preload

*preload* is a program written by Behdad Esfahbod which runs as a [daemon](Systemd.md) and records statistics about usage of programs using Markov chains; files of more frequently-used programs are, during a computer's spare time, loaded into memory. This results in faster startup times as less data needs to be fetched from disk.

### Installation

[Install](Help/Reading.md#installation-of-packages) the [preload](https://aur.archlinux.org/packages/preload/) (AUR) package. You may now [start](Help/Reading.md#control-of-systemd-units) the systemd service `preload`, and/or [enable](Help/Reading.md#control-of-systemd-units) it in order to start at boot.

### Configuration

The configuration file is located in `/etc/preload.conf`, it contains default settings that should be suitable for regular users. The `cycle` option lets you configure how often to ping the preload system to update its model of which applications and libraries to cache.

## See also

- [wikipedia:Preload\_(software)](https://en.wikipedia.org/wiki/Preload_%28software%29)
- [Improve boot performance](Improving_performance/Boot_process.md)
