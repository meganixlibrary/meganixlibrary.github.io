---
title: "KiwiIRC"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/KiwiIRC"
license: "GFDL-1.3-or-later"
categories: ["Internet Relay Chat", "Web applications"]
revision: 873997
updated: "2026-05-15"
---

# KiwiIRC

[KiwiIRC](https://kiwiirc.com) is a hand-crafted IRC client that you can enjoy. Designed to be used easily and freely.

## Installation

[Install](Help/Reading.md#installation-of-packages) either [kiwiirc-server-bin](https://aur.archlinux.org/packages/kiwiirc-server-bin/) (AUR) or [kiwiirc-git](https://aur.archlinux.org/packages/kiwiirc-git/) (AUR).

## Running

### Apache

Create the Apache configuration file:

`/etc/httpd/conf/extra/kiwiirc.conf`
```
Alias /kiwiirc "/usr/share/webapps/kiwiirc"
<Directory "/usr/share/webapps/kiwiirc">
    AllowOverride All
    Options FollowSymlinks
    Require all granted
</Directory>
```

And include it in `httpd.conf`:

`/etc/httpd/conf/httpd.conf`
```
# kiwiirc configuration
Include conf/extra/kiwiirc.conf
```

After making changes to the Apache configuration file, [restart](Help/Reading.md#control-of-systemd-units) `httpd.service`.

### Lighttpd

Configuring [Lighttpd](Lighttpd.md), make sure `mod_alias` has been enabled.

Add the following alias for kiwiirc to the config:

```
alias.url = ( "/kiwiirc" => "/usr/share/webapps/kiwiirc/")
```
