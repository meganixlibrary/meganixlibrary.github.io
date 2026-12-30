---
title: "Cacti"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Cacti"
license: "GFDL-1.3-or-later"
categories: ["Network monitoring", "Web applications"]
revision: 857659
updated: "2025-12-20"
---

# Cacti

[Cacti](https://www.cacti.net/) is a web-based system monitoring and graphing solution.

## Installation

To use cacti, you need a working [web server](List_of_applications/Internet/web-servers.md) (e.g. [Nginx](Nginx.md) or [Apache HTTP Server](Apache_HTTP_Server.md)) setup, that forwards requests to an application server (e.g. [uWSGI](UWSGI.md) or [php-fpm](https://archlinux.org/packages/?name=php-fpm)).

Next, [install](Help/Reading.md#installation-of-packages) [cacti](https://archlinux.org/packages/?name=cacti) and configure [MariaDB](MariaDB.md), if a local MySQL server will be used.

> **Note:** Cacti should only be accessed over [TLS](Transport_Layer_Security.md) (unless accessed directly from the machine running it), as it otherwise exposes passwords and user data.

## Configuration

To serve cacti top level instead of under `/cacti/` (i.e. `https://example.tld/` instead of `https://example.tld/cacti/`) use the `$url_path` configuration option:

`/etc/webapps/cacti/config.php`
```
$url_path = '/';
```

### PHP

> **Note:** Due to an unresolved upstream issue, cacti is unable to stay in its own [PHP](PHP.md) environment [\[1\]](https://github.com/Cacti/cacti/issues/2643). Required [PHP](PHP.md) modules have to be activated in the system's global `/etc/php/php.ini`.

Cacti requires the following [PHP extensions](PHP.md#extensions) to be enabled:

`/etc/php/php.ini`
```
extension=gd
extension=gettext
extension=gmp
extension=ldap
extension=mysqli
extension=pdo_mysql
extension=snmp
extension=sockets
```

Cacti needs certain directories and executables in [PHP](PHP.md)'s `open_basedir` [\[2\]](https://www.php.net/manual/en/ini.core.php#ini.open-basedir) to function properly:

```
/tmp/:/usr/share/webapps/cacti:/etc/webapps/cacti:/var/cache/cacti:/var/lib/cacti:/var/log/cacti:/proc/meminfo:/usr/bin/rrdtool:/usr/bin/snmpget:/usr/bin/snmpwalk:/usr/bin/snmpbulkwalk:/usr/bin/snmpgetnext:/usr/bin/snmptrap:/usr/bin/sendmail:/usr/bin/php:/usr/bin/spine:/usr/share/fonts/TTF/
```

Cacti requires `date.timezone` to be set in `/etc/php/php.ini`. Check upstream documentation [\[3\]](https://www.php.net/manual/en/datetime.configuration.php#ini.date.timezone) and [time zone](System_time.md#time-zone) for reference.

### SNMP

If it is necessary for cacti to monitor the machine that it is running on, configure [snmpd](Snmpd.md).

### MySQL

Cacti needs its own database in which to store its data, and a database user account to access the database.

Run the following commands as root:

```
# mysqladmin -u root -p create cactidb
# mysql -u root -p cactidb </usr/share/webapps/cacti/cacti.sql
# mysql -u root -p
mysql> GRANT ALL ON cactidb.* TO cactiuser@localhost IDENTIFIED BY 'some_password';
mysql> FLUSH PRIVILEGES;
mysql> exit
```

Alternatively, use [PhpMyAdmin](PhpMyAdmin.md) to achieve the same results:

- Create an empty database called `cactidb`.
- Import the file `/usr/share/webapps/cacti/cacti.sql` into the `cactidb` database.
- Create a user `cactiuser`, and grant this user privileges to access the `cactidb` database.

Add the database details:

`/etc/webapps/cacti/config.php`
```
$database_type = "mysql";
$database_default = "cactidb";
$database_username = "cactiuser";
$database_password = "some_password";
```

## Hosting

> **Note:** Cacti needs to be run as its own user and group (i.e. `cacti`). It is using `/etc/webapps/cacti`, `/var/lib/cacti`, `/var/log/cacti` and `/run/cacti` for configurations, caches, logs and (potentially) sockets (respectively)!

### Apache

> **This article or section needs expansion.** **Reason:** Apache section needs [uWSGI](UWSGI.md) example. (Discuss in [Talk:Cacti](https://wiki.archlinux.org/title/Talk:Cacti))

The [apache](Apache_HTTP_Server.md) [web server](List_of_applications/Internet/web-servers.md) can serve dynamic web applications with the help of modules, such as [mod_proxy_fcgi](https://httpd.apache.org/docs/current/mod/mod_proxy_fcgi.html) or [mod_proxy_uwsgi](https://httpd.apache.org/docs/current/mod/mod_proxy_uwsgi.html).

#### php-fpm

[Install](Help/Reading.md#installation-of-packages) and configure [Apache HTTP Server](Apache_HTTP_Server.md) with [php-fpm](Apache_HTTP_Server.md#using-php-fpm-and-mod_proxy_fcgi). Use a [pool](https://www.php.net/manual/en/install.fpm.configuration.php) run as user and group `cacti`. The socket file should be accessible by the `http` user and/or group, but needs to be located below `/run/cacti`.

Include the following configuration in your [Apache HTTP Server](Apache_HTTP_Server.md) configuration (i.e. `/etc/httpd/conf/httpd.conf`) and [restart](Help/Reading.md#control-of-systemd-units) the [web server](List_of_applications/Internet/web-servers.md):

`/etc/httpd/conf/cacti.conf`
```
Alias /cacti "/usr/share/webapps/cacti"
<Directory "/usr/share/webapps/cacti">
    DirectoryIndex index.html index.php
    <FilesMatch \.php$>
        SetHandler "proxy:unix:/run/cacti/cacti.sock|fcgi://localhost/"
    </FilesMatch>
    AllowOverride All
    Options FollowSymlinks
    Require all granted
</Directory>
```

The file `/usr/share/webapps/cacti/.htaccess` also controls access. Configure or remove it.

### Nginx

[Nginx](Nginx.md) can proxy application servers such as [php-fpm](https://archlinux.org/packages/?name=php-fpm) and [uWSGI](UWSGI.md), that run a dynamic web application. The following examples describe a folder based setup over a non-default port (for simplicity).

> **Tip:** For server entry management in [nginx](Nginx.md) have a look at [Nginx#Managing server entries](Nginx.md#managing-server-entries).

> **Note:** Postfixadmin ships a configuration for [uWSGI](UWSGI.md).

#### php-fpm

[Install](Help/Reading.md#installation-of-packages) [php-fpm](https://archlinux.org/packages/?name=php-fpm). Setup [nginx](Nginx.md) with [php-fpm](Nginx.md#php-implementation) and use a [pool](https://www.php.net/manual/en/install.fpm.configuration.php) run as user and group `cacti`. The socket file should be accessible by the `http` user and/or group, but needs to be located below `/run/cacti`. This can be achieved by adding the following lines to the php-fpm configuration and [restarting](Help/Reading.md#control-of-systemd-units) it.

`/etc/php/php-fpm.d/www.conf`
```
[cacti]
user = cacti
group = cacti
listen = /run/cacti/cacti.sock
listen.owner = http
listen.group = http
pm = ondemand
pm.max_children = 4
```

Add the following configuration for [nginx](Nginx.md) and [restart](Help/Reading.md#control-of-systemd-units) it.

`/etc/nginx/sites-available/cacti.conf`
```
server {
  listen 8081;
  server_name cacti;
  root /usr/share/webapps/cacti/;
  index index.php;
  charset utf-8;
     
  access_log /var/log/nginx/cacti-access.log;
  error_log /var/log/nginx/cacti-error.log;
     
  location / {
    try_files $uri $uri/ index.php;
  }
   
  location ~* \.php$ {
    fastcgi_split_path_info ^(.+\.php)(/.+)$;
    include fastcgi_params;
    fastcgi_pass unix:/run/cacti/cacti.sock;
    fastcgi_index index.php;
    include fastcgi_params;
    fastcgi_param SCRIPT_FILENAME $document_root$fastcgi_script_name;
    fastcgi_buffer_size 16k;
    fastcgi_buffers 4 16k;
  }
}
```

#### uWSGI

[Install](Help/Reading.md#installation-of-packages) [uwsgi-plugin-php](https://archlinux.org/packages/?name=uwsgi-plugin-php), create a per-application socket for [uWSGI](UWSGI.md) (see [UWSGI#Accessibility of uWSGI socket](UWSGI.md#accessibility-of-uwsgi-socket) for reference) and [enable](Help/Reading.md#control-of-systemd-units) and [start](Help/Reading.md#control-of-systemd-units) the `cacti@uwsgi-secure.socket` unit.

Add the following configuration for nginx and [restart](Help/Reading.md#control-of-systemd-units) [nginx](Nginx.md).

`/etc/nginx/sites-available/cacti.conf`
```
    server {
      listen 8081;
      server_name cacti;
      root /usr/share/webapps/cacti/;
      index index.php;
      charset utf-8;
     
      access_log /var/log/nginx/cacti-access.log;
      error_log /var/log/nginx/cacti-error.log;
     
      location / {
        try_files $uri $uri/ index.php;
      }

      # pass all .php or .php/path urls to uWSGI
      location ~ ^(.+\.php)(.*)$ {
        include uwsgi_params;
        uwsgi_modifier1 14;
        uwsgi_pass unix:/run/cacti/cacti.sock;
      }
    }
```

## Setup

Open a browser and go to http://your_server/cacti/. You should be welcomed with the cacti installer.

- Login with username "admin" and password "admin".
- Change the password as requested, click *Save*.
- Follow the remaining install steps and recommendations.
- (Optional) If you chose to install spine, follow these instructions to set it up.
  - Click on *Settings*, on the left panel of the Console tab.
  - Select the *Poller* tab.
  - Change Poller Type to spine.
  - Adjust any other settings on the page as desired, then click *Save*.
  - Select the *Paths* tab.
  - Set Spine Poller File Path to `/usr/bin/spine` and click *Save*.

## Tips and tricks

### Spine

Optionally, install [cacti-spine](https://aur.archlinux.org/packages/cacti-spine/) (AUR), a faster poller for cacti. configure it with database access details:

`/etc/spine.conf`
```
DB_User cactiuser
DB_Pass some_password
```

### systemd

> **Tip:** The configuration for [uWSGI](UWSGI.md) integrates a cron based approach, that makes a separate systemd unit not necessary.

Cacti uses a poller to collect data, so create a [systemd](Systemd.md) service to run `poller.php`, and a timer to run the service every 5 minutes:

`/etc/systemd/system/cacti_poller.service`
```
[Unit]
Description=Cacti Poller

[Service]
User=cacti
Type=simple
ExecStart=/usr/bin/php /usr/share/webapps/cacti/poller.php
```

`/etc/systemd/system/cacti_poller.timer`
```
[Unit]
Description=Cacti Poller Timer

[Timer]
OnCalendar=*:0/5:0
Unit=cacti_poller.service
AccuracySec=1

[Install]
WantedBy=multi-user.target
```

> **Note:** Do not start or enable `cacti_poller.service`. Instead, [start/enable](Help/Reading.md#control-of-systemd-units) `cacti_poller.timer` only, which calls the service every 5 minutes.

> **Tip:** [journalctl](Systemd/Journal.md) can be used to watch for the poller's log messages, which will resemble the following:
> ```
> Sep 27 15:50:00 hoom php[4072]: OK u:0.00 s:0.01 r:0.35
> Sep 27 15:50:00 hoom php[4072]: OK u:0.00 s:0.01 r:0.38
> Sep 27 15:50:00 hoom php[4072]: OK u:0.00 s:0.01 r:0.40
> Sep 27 15:50:01 hoom php[4072]: 09/27/2015 03:50:01 PM - SYSTEM STATS: Time:0.6176 Method:cmd.php Processes:1 Threads:N/A Hosts:5 HostsPerProcess:5 DataSources:169 RRDsProcessed:15
> ```

## See also

- <https://cacti.net>
