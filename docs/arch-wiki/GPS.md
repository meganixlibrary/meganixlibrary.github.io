---
title: "GPS"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/GPS"
license: "GFDL-1.3-or-later"
categories: ["Hardware"]
revision: 885753
updated: "2026-09-16"
---

# GPS

There is a variety of [Global Positioning System](https://en.wikipedia.org/wiki/Global_Positioning_System) (GPS) hardware receivers supported in Arch Linux:

- [Bluetooth](Bluetooth.md) GPS adapters
- USB GPS adapters (internal or external)
- WWAN-integrated adapters (some [Laptop/HP](Laptop/HP.md) EliteBook modules for example)
- Smartphones are able to relay GPS data over USB or Bluetooth with additional software

## Drivers

Usually a GPS device is presented as a serial device and the kernel uses a standard driver, but in some cases the drivers such as [mtkbabel](https://aur.archlinux.org/packages/mtkbabel/) (AUR) or [mbm-gpsd-pl4nkton-git](https://aur.archlinux.org/packages/mbm-gpsd-pl4nkton-git/) (AUR) need to be [installed](Help/Reading.md#installation-of-packages).

## Interfaces

GPS does not have a very unified interfacing and configuration in Linux. The raw GPS data is printed on the serial device and programs interpret the location by themselves, occupying the device in the process. Sharing the GPS adapter to multiple applications is possible with [gpsd](https://archlinux.org/packages/?name=gpsd).

### GPSD

[GPSD](https://gpsd.gitlab.io/gpsd/index.html) is a daemon to query the serial GPS device and make its output available on a TCP server. It is the most standard GPS interface in Linux and GPS-aware applications usually support it.

### ModemManager

ModemManager is a Linux WWAN modem support package which interfaces with [NetworkManager](NetworkManager.md). It also supports querying GPS coordinates from GPS-enabled WWAN cards and it even displays the location in the [modem-manager-gui](https://archlinux.org/packages/?name=modem-manager-gui). The most important commands are:

#### View locationing capabilities

```
# mmcli -m 0 --location-status
```

#### Enable GPS

```
# mmcli -m 0 --location-enable-gps-raw --location-enable-gps-nmea
```

#### Display location

```
# watch mmcli -m 0 --location-get
```

#### Disable GPS

```
# mmcli -m 0 --location-disable-gps-raw --location-disable-gps-nmea
```

## Clients

The [gpsd](https://archlinux.org/packages/?name=gpsd) package provides `cgps`, a simple console-based client for showing the current GPS device status.

### Time synchronization

See [Network Time Protocol daemon#Using ntpd with GPS](Network_Time_Protocol_daemon.md#using-ntpd-with-gps)

## See also

- [Enabling GPS location in ModemManager](https://sigquit.wordpress.com/2012/03/29/enabling-gps-location-in-modemmanager/)
