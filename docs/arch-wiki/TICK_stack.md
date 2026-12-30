---
title: "TICK stack"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/TICK_stack"
license: "GFDL-1.3-or-later"
categories: ["Monitoring", "Database management systems"]
revision: 847412
updated: "2025-09-26"
---

# TICK stack

**Related articles**

- [Prometheus](Prometheus.md)
- [Grafana](Grafana.md)

The TICK stack is a collection of associated technologies that consists of **T**elegraf, **I**nfluxDB, **C**hronograf and **K**apacitor. They combine to deliver a platform for storing, capturing, monitoring and visualizing data that is in time series.

The TICK stack consists of the following technologies:

- [#Telegraf](TICK_stack.md#telegraf) – collection of time sequential data from a range of sources including IoT devices.
- [#InfluxDB](TICK_stack.md#influxdb) – high performance and efficient database store for handling high volumes of time-series data.
- [#Chronograf](TICK_stack.md#chronograf) – real-time visualization of InfluxDB data.
- [#Kapacitor](TICK_stack.md#kapacitor) – monitoring and alerting based on views of InfluxDB data and anomalies contained within those views.

> **Note:** These components do not have to be used altogether. Also they can be replaced with other preferred tools (e.g. [Grafana](Grafana.md) instead of Chronograf) or not used at all (e.g. Kapacitor).

## Telegraf

### Installation

[Install](Help/Reading.md#installation-of-packages) the [telegraf](https://aur.archlinux.org/packages/telegraf/) (AUR) or the [telegraf-bin](https://aur.archlinux.org/packages/telegraf-bin/) (AUR) package.

### Configuration

Main configuration file is stored at `/etc/telegraf/telegraf.conf`. For available plugins, configuration and customization, see [upstream documentation](https://docs.influxdata.com/telegraf/).

Also [start/enable](Help/Reading.md#control-of-systemd-units) `telegraf.service`.

## InfluxDB

### Installation

[Install](Help/Reading.md#installation-of-packages) the [influxdb](https://archlinux.org/packages/?name=influxdb) package.

### Configuration

For configuration, see [upstream documentation](https://docs.influxdata.com/influxdb/).

Also [start/enable](Help/Reading.md#control-of-systemd-units) `influxdb.service`.

## Chronograf

### Installation

Install the [chronograf-bin](https://aur.archlinux.org/packages/chronograf-bin/) (AUR) package.

### Configuration

Main configuration file is stored at `/etc/chronograf/chronograf.conf`. For configuration, see [upstream documentation](https://docs.influxdata.com/chronograf/).

Also [start/enable](Help/Reading.md#control-of-systemd-units) `chronograf.service`.

## Kapacitor

### Installation

Install the [kapacitor](https://aur.archlinux.org/packages/kapacitor/) (AUR) or the [kapacitor-bin](https://aur.archlinux.org/packages/kapacitor-bin/) (AUR) package.

### Configuration

Main configuration file is stored at `/etc/kapacitor/kapacitor.conf`. For configuration, see [upstream documentation](https://docs.influxdata.com/kapacitor/). Many examples can also be found in [official github repository](https://github.com/influxdata/kapacitor-course).

Also [start/enable](Help/Reading.md#control-of-systemd-units) `kapacitor.service`.

## See also

- [Flux](https://docs.influxdata.com/flux/)
- [InfluxDB 2.\*](https://v2.docs.influxdata.com/)
