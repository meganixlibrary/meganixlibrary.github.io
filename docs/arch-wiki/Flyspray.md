---
title: "Flyspray"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Flyspray"
license: "GFDL-1.3-or-later"
categories: ["Issue tracking systems"]
revision: 835692
updated: "2025-06-12"
---

# Flyspray

**Related articles**

- [LAMP](Category/Web_applications.md)

[Flyspray](https://www.flyspray.org/) is a bug tracking system written in [PHP](PHP.md). FlySpray was notably used by Arch Linux itself.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [flyspray](https://aur.archlinux.org/packages/flyspray/) (AUR) package. Flyspray requires a web server such as [Apache HTTP Server](Apache_HTTP_Server.md) with [PHP](PHP.md), and an SQL server such as [MySQL](MySQL.md) or [PostgreSQL](PostgreSQL.md).

### Apache Setup

> **Note:** You will need to have [Apache HTTP Server](Apache_HTTP_Server.md) configured to run with [PHP](PHP.md). Check [Apache HTTP Server#PHP](Apache_HTTP_Server.md#php) for instructions. Make sure to uncomment `extension=mysqli` in `/etc/php/php.ini`.

You will need to create a configuration file for Apache to find your Flyspray install. Create the following file:

`/etc/httpd/conf/extra/flyspray.conf`
```
Alias /flyspray "/usr/share/webapps/flyspray"
<Directory "/usr/share/webapps/flyspray">
	AllowOverride All
	Options FollowSymlinks
	Require all granted
	php_admin_value open_basedir "/srv/http/:/tmp/:/usr/share/webapps/flyspray"
</Directory>
```

You will then need to edit `/etc/webapps/flyspray/.htaccess` and change `deny from all` to `allow from all`. You should now be able to navigate to the flyspray interface (e.g. <http://localhost/flyspray>) and it will show a page of pre-installation checks. Any issues here should be resolved before continuing.
