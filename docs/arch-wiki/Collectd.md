---
title: "Collectd"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Collectd"
license: "GFDL-1.3-or-later"
categories: ["Monitoring"]
revision: 857706
updated: "2025-12-20"
---

# Collectd

**Related articles**

- [TICK stack](TICK_stack.md)
- [Grafana](Grafana.md)
- [Prometheus](Prometheus.md)
- [Munin](Munin.md)

[Collectd](https://collectd.org) is a daemon for collecting, storing and exporting system and application performance metrics periodically. It has many built-in plugins from which it can gather metrics.

It can export to various formats and can send notifications/emails at certain thresholds.

## Installation

A [collectd](https://aur.archlinux.org/packages/collectd/) (AUR) package can be installed from the AUR. This package is configured to build with many common plugins.

## Configuration

The default configuration can be found at `/etc/collectd.conf`.

A plugin can be enabled with `LoadPlugin`.

For instance to enable the mysql plugin just uncomment:

```
#LoadPlugin mysql
```

For more info see [collect.conf(5)](https://www.collectd.org/documentation/manpages/collectd.conf.html).

> **Warning:** LoadPlugin lines in the default config starting with ## are for plugins which are not built. They can not be enabled.

## Creating Graphs

Collectd has no built-in frontend. It does support many output formats and many front-ends are built specifically with collectd in mind.

See this [list of front-ends](https://github.com/collectd/collectd/wiki/List-of-front-ends).

Collectd's collected data can be found in `/var/lib/collectd/<hostname>`.

### Contrib scripts

Collectd also has a [contrib](https://github.com/collectd/collectd/tree/main/contrib) folder in its repository. This contains various contributed scripts. Many of these are meant for use with cgi.

For instance install and run `collect2html.pl` to generate an html webpage with a graph for each collected metric.

### Rrdtool

The default output format of collectd is rrd. This data can be graphed using [rrdtool](https://rrdtool.org).

To graph the last hour of memory usage:

```
rrdtool graph output.png \
                --start end-1h \
                --end now \
                --title "Memory Usage - Last Hour" \
                --width 600 \
                --height 200 \
                DEF:avg=/var/lib/collectd/localhost/memory/memory-used.rrd:value:AVERAGE \
                LINE1:avg#FF0000:"Memory Used"
```

## See also

- [Official homepage](https://collectd.org)
- [Official documentation](https://www.collectd.org/documentation/)
- [Official Github Wiki](https://github.com/collectd/collectd/wiki)
