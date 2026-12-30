---
title: "Naemon"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Naemon"
license: "GFDL-1.3-or-later"
categories: ["Network monitoring"]
revision: 876295
updated: "2026-05-23"
---

# Naemon

[Naemon](https://www.naemon.io/) is the new monitoring suite that aims to be faster and more stable, while giving you a clearer view of the state of your network.

## Installation

[Install](Help/Reading.md#installation-of-packages) [naemon](https://aur.archlinux.org/packages/naemon/) (AUR).

Copy `/etc/naemon/examples/*` to `/etc/naemon/conf.d/` if you want some example hosts and services to start with.

Install the plugins from [monitoring-plugins](https://archlinux.org/packages/?name=monitoring-plugins) as well as [fping](https://archlinux.org/packages/?name=fping).

## Web interface

Install [thruk](https://aur.archlinux.org/packages/thruk/) (AUR), then uncomment:

`/etc/naemon/naemon.cfg`
```
broker_module=/usr/lib/naemon/naemon-livestatus/livestatus.so /var/cache/naemon/live
```

Thruk is a fast, modern GUI. A demo is available at <http://thruk.org/demo.html>.

### Apache configuration

Add the http user to the naemon group:

```
# usermod -aG naemon http
```

Load modules and include naemon-thruk.conf:

`/etc/httpd/conf/httpd.conf`
```
LoadModule rewrite_module modules/mod_rewrite.so                            
LoadModule fcgid_module modules/mod_fcgid.so 

Include conf/extra/thruk.conf
```

Set the thruk_user and thruk_group to naemon:

`/etc/thruk/thruk_local.conf`
```
thruk_user=naemon
thruk_group=naemon
```

[Restart](Help/Reading.md#control-of-systemd-units) `httpd.service` and navigate to <http://localhost/thruk/>

The default username and password is `thrukadmin:thrukadmin`.

## See also

- [FAQ](https://www.naemon.io/documentation/faq/)
- [op5 on Naemon, Nagios and the future](https://www.op5.com/blog/news/op5-naemon-nagios-future/)
- [Andreas Ericsson: The future of Nagios](https://www.youtube.com/watch?v=YgbbyyNIiHc)
