---
title: "Netdata"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Netdata"
license: "GFDL-1.3-or-later"
categories: ["System monitors"]
revision: 859867
updated: "2026-01-02"
---

# Netdata

[netdata](https://github.com/firehol/netdata/) is a system for distributed real-time performance and health monitoring. *netdata* is created by the group that also created [FireHOL and FireQOS](FireHOL.md).

*netdata* is designed to permanently run on all systems (physical and virtual servers, containers, IoT devices), without disrupting their core function.

Netdata allows to create dashboards of multiple servers, which stream on the fly the data from them to the browser. This functionality is called cloud and available through their website. This service is free of charge.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [netdata](https://archlinux.org/packages/?name=netdata) package. The installation package includes [go.d.plugin](https://github.com/netdata/go.d.plugin/).

[Start/enable](Help/Reading.md#control-of-systemd-units) the `netdata` service.

## Configuration

Netdata reads its configuration file from `/etc/netdata/netdata.conf`. This configuration file is not needed by default. Netdata works with the default settings without it, but it does allow you to adapt the general behavior of Netdata. You can find all these settings (and their default values) by accessing the <http://localhost:19999/netdata.conf> URL.

The plugins folders is at `/usr/lib/netdata` and their configuration at `/usr/lib/netdata/conf.d`.

### Enable cloud connection

The old way to connect to Netdata Cloud (`netdata-claim.sh`) was deprecated in favor of the "kickstart" script that is not provided as part of the Netdata package. As such, the way to get the connection online is:

1. Make sure the `netdata` package is installed and the `netdata` systemd service is running already. Otherwise the script may try to make changes to your system outside the package manager.
2. Go to the Netdata Cloud dashboard and copy the "kickstart" command (with claim tokens etc) for adding a new node.
3. Add the `--claim-only` argument to the command line before running it.

The node should then show up in the dashboard but upgrades will be managed by Pacman as per usual.

### Disable cloud integration

To hide all Netdata Cloud advertisements and connection attempts:

`/var/lib/netdata/cloud.d/cloud.conf`
```
[global]
    enabled = no
```

If the `/var/lib/netdata/cloud.d/` folder does not exist (which is the case if Netdata was just installed without starting it for the first time), create it:

```
# mkdir -p /var/lib/netdata/cloud.d
# chown -R netdata:netdata /var/lib/netdata
```

### Behind a web server

*netdata* can be run behind another web server (proxy) and you can configure it accordingly. The *netdata* [documentation](https://docs.netdata.cloud/) has examples for [Apache](https://docs.netdata.cloud/docs/running-behind-apache), [Nginx](https://docs.netdata.cloud/docs/running-behind-nginx), [lighttpd](https://docs.netdata.cloud/docs/running-behind-lighttpd), [haproxy](https://docs.netdata.cloud/docs/running-behind-haproxy) and [caddy](https://docs.netdata.cloud/docs/running-behind-caddy).

### Built-in web server

*netdata* is accessible at <http://localhost:19999/> by default.

To enable remote IPv4 (`0.0.0.0`) and IPv6 (`[::]`) access, edit `/etc/netdata/netdata.conf`:

```
[web]
    bind to = 0.0.0.0 [::]
```

### Telemetry

Netdata collects anonymous usage information through its own infrastructure and via [PostHog](https://github.com/PostHog/posthog) by default. To opt out of this telemetry functionality, create the following configuration file:

```
# touch /etc/netdata/.opt-out-from-anonymous-statistics
```

More details on the data gathered can be found [here](https://learn.netdata.cloud/docs/netdata-agent/configuration/anonymous-telemetry-events).

### Optimization

*netdata* can be optimized for different scenarios.[\[1\]](https://learn.netdata.cloud/docs/netdata-agent/configuration/how-to-optimize-the-netdata-agent-s-performance)

## See also

- [Wikipedia:Netdata](https://en.wikipedia.org/wiki/Netdata)
