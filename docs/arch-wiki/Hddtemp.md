---
title: "Hddtemp"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Hddtemp"
license: "GFDL-1.3-or-later"
categories: ["System monitors"]
revision: 846473
updated: "2025-09-08"
---

# Hddtemp

**Related articles**

- [lm_sensors](Lm_sensors.md)
- [Conky](Conky.md)

[Hddtemp](https://savannah.nongnu.org/projects/hddtemp/) is a small utility (with daemon) that gives the hard-drive temperature via [S.M.A.R.T.](S.M.A.R.T.md) (for drives supporting this feature).

> **Tip:** A more versatile option to access drives temperatures is [lm_sensors](Lm_sensors.md), as it also handles other data.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [hddtemp](https://archlinux.org/packages/?name=hddtemp) package.

## Usage

Hddtemp requires [root user](Users_and_groups.md#overview) privileges. The command `hddtemp` must be followed by at least one drive's location. You can list several drives separated by spaces:

```
# hddtemp /dev/disk/by-id/wwn-0x60015ee0000b237f /dev/sdX2 ... /dev/sdXn
```

> **Note:** Block device naming under `/dev/`, like `/dev/sdX`, is inconsistent. See [Persistent block device naming](Persistent_block_device_naming.md) for more information.

Further usage information is available in [hddtemp(8)](https://man.archlinux.org/man/hddtemp.8).

## Daemon

Running the daemon allows access to the temperature information via TCP/IP as a regular user. This is useful for scripts and system monitors.

The daemon is [controlled](Systemd.md#using-units) by `hddtemp.service`.

To get the temperature, connect to the daemon which listens on port 7634.

With [inetutils](https://archlinux.org/packages/?name=inetutils):

```
$ telnet localhost 7634
```

With [openbsd-netcat](https://archlinux.org/packages/?name=openbsd-netcat):

```
$ nc localhost 7634
```

Both outputs are similar to:

```
|/dev/sda|ST3500413AS|32|C||/dev/sdb|ST2000DM001-1CH164|36|C|
```

For a better looking statistic:

`$ nc localhost 7634 |sed 's/|//m' | sed 's/||/ \n/g' | awk -F'|' '{print $1 " " $3 " " $4}'`
```
/dev/sda 32 C 
/dev/sdb 36 C
```

### Override default disk

The default Hddtemp daemon only monitors `/dev/sda`. If you have multiple disks, you need to [override](Systemd.md#editing-provided-units) the default configuration to monitor them.

If you will need to know which hard drives support monitoring, you can check with [smartmontools](https://archlinux.org/packages/?name=smartmontools). [Edit](Systemd.md#editing-provided-units) `hddtemp.service`:

```
[Service]
ExecStart=
ExecStart=/usr/bin/hddtemp --daemon --foreground /dev/disk/by-id/wwn-0x60015ee0000b237f /dev/sdb --listen=127.0.0.1
```

Change the device names to the ones you want to monitor.

After editing, save the file and exit from editor. [systemd](Systemd.md) will apply changes and reload `hddtemp` service automatically.

You can also use the [auto-generate](https://github.com/AndyCrowd/auto-generate-configuration-files/blob/master/gen-customexec.conf-hddtemp.sh) script will detect supported hard drives using [smartmontools](https://archlinux.org/packages/?name=smartmontools) and print to the stdout.

## Monitors

Hddtemp can be integrated with [system monitors](List_of_applications/Utilities/system.md#system-monitors). [Conky](Conky.md) has built in support for Hddtemp in daemon mode. Just [enable](Help/Reading.md#control-of-systemd-units) `hddtemp.service` and add `$hddtemp °C` to your Conky configuration file.

## Solid State Drives

Hddtemp usually reads field `194` from the smart data of the drive. In SSDs temperature information is usually stored in field `190`. To obtain these information, one can run:

```
# smartctl --all /dev/sdx
```

or

```
# hddtemp --debug /dev/sdx
```

where `/dev/sdx` is the drive (use [lsblk](Device_file.md#lsblk) to check this).

Alternatively, add a new entry in `/etc/hddtemp.db`. For example:

```
# echo '"Samsung SSD 840 EVO 250GB" 190 C "Samsung SSD 840 EVO 250GB"' >> /etc/hddtemp.db
```
