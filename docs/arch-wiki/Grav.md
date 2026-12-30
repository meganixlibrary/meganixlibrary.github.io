---
title: "Grav"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Grav"
license: "GFDL-1.3-or-later"
categories: ["Content management systems"]
revision: 884424
updated: "2026-09-06"
---

# Grav

**Related articles**

- [PHP](PHP.md)
- [Nginx](Nginx.md)
- [UWSGI](UWSGI.md)
- [Apache HTTP Server](Apache_HTTP_Server.md)

From [Wikipedia](https://en.wikipedia.org/wiki/Grav_%28CMS%29):

Grav is a free software, self-hosted content management system (CMS) written in the PHP programming language and based on the Symfony web application framework. It uses a flat file database for both backend and frontend.

Grav is designed to have a shallow learning curve, and to be easy to set up. The focus of Grav is speed and simplicity, rather than an abundance of built-in features that come at the expense of complexity.

## Prerequisites

Grav comes with surprisingly few prerequisites by itself. Of course as a web application written in PHP it needs [PHP](PHP.md). The only required PHP module is [php-gd](https://archlinux.org/packages/?name=php-gd). A [few others](https://learn.getgrav.org/17/basics/requirements#php-requirements) are also required but already part of the bare PHP installation. The following PHP modules are optional but highly recommended for better performance:

- [php-apcu](https://archlinux.org/packages/?name=php-apcu) for increased cache performance
- [php-yaml](https://aur.archlinux.org/packages/php-yaml/) (AUR) for native YAML processing dramatically increasing performance

Although Grav can serve the content [on its own](https://getgrav.org/blog/using-builtin-webserver) this article describes a setup with a full blown web server in front. So you need:

- A web server: [Apache HTTP Server](Apache_HTTP_Server.md) or [nginx](Nginx.md) or others
- An application server: [uWSGI](UWSGI.md) (together with [uwsgi-plugin-php](https://archlinux.org/packages/?name=uwsgi-plugin-php)) or [FPM](https://cwiki.apache.org/confluence/display/HTTPD/PHP-FPM)

The following combinations will be covered:

- nginx → uWSGI (plus uwsgi-plugin-php)
- nginx → FPM,
- Apache (using mod_proxy_uwsgi) → uWSGI (plus uwsgi-plugin-php)
- Apache (using mod_proxy_fcgi) → FPM

The installation of Grav complies with Arch Linux' [web application package guidelines](https://wiki.archlinux.org/title/Web_application_package_guidelines). This means among other details that Grav must be run with its own system user (*grav*). So it is not possible anymore to execute the PHP code directly in the Apache process by means of [php-apache](https://archlinux.org/packages/?name=php-apache).

## Installation

[Install](Help/Reading.md#installation-of-packages) the [grav](https://aur.archlinux.org/packages/grav/) (AUR) package. This automatically takes care of installing the two requires dependencies [php](https://archlinux.org/packages/?name=php) and [php-gd](https://archlinux.org/packages/?name=php-gd). Also install [php-apcu](https://archlinux.org/packages/?name=php-apcu) and [php-yaml](https://aur.archlinux.org/packages/php-yaml/) (AUR) - preferrably as a dependency (`--asdeps`). Comment the only line in `/etc/php/conf.d/yaml.ini`. Do not modify `/etc/php/conf.d/apcu.ini`, i.e. leave the only line commented. Activating these two extensions for Grav will be taken care of in other places (see below).

## Application server

There are two prevalent application servers that can be used to process PHP code: [uWSGI](UWSGI.md) or [FPM](https://cwiki.apache.org/confluence/display/HTTPD/PHP-FPM). *FPM* is specialized on PHP. The protocol used between the web server and *FPM* is *fastcgi*. The tool has been [part of the PHP distribution](https://www.php.net/manual/en/install.fpm.php) since many years and is actively maintained. The downside being that the [official documentation](https://www.php.net/manual/en/install.fpm.configuration.php) leaves much room for improvement. *uWSGI* on the other hand can serve code written in a [handful of languages](https://uwsgi-docs.readthedocs.io/en/latest/LanguagesAndPlatforms.html) by means of language specific plugins. The protocol used is *uwsgi* (lowercase). The tool is [extensively documented](https://uwsgi-docs.readthedocs.io/en/latest/index.html) - albeit the sheer amount of documentation can become confusing and unwieldy. Maintainance has [slowed down](https://github.com/unbit/uwsgi/commits/master) significantly - this applies especially for the [PHP plugin](https://github.com/unbit/uwsgi/commits/master/plugins/php).

### uWSGI

> **Warning:** As of 2022-01-04 when PHP 8.1 became available in Arch Linux' Extra repository the PHP plugin of uWSGI was broken. (See [FS#73470](https://bugs.archlinux.org/task/73470)) As of release 2.0.20-5 of this plugin it is working for now but note there are [concerns](https://github.com/unbit/uwsgi/issues/2287) about the long-term viability of the project.

uWSGI has its own [article](UWSGI.md). A lot of useful information can be found there. Install [uwsgi](https://archlinux.org/packages/?name=uwsgi) and the plugin [uwsgi-plugin-php](https://archlinux.org/packages/?name=uwsgi-plugin-php) - preferrably as dependencies, i.e. with `--asdeps`. Setup of your Grav application requires only copying one file and defining one systemd service.

#### grav.ini

Copy the Grav specific uWSGI setup file to the appropriate location.

```
# cp /usr/share/webapps/grav/webserver-configs/uwsgi-grav.ini /etc/uwsgi/grav.ini
```

Make sure `grav.ini` is owned and only writeable by root, i.e. `-rw-r--r-- 1 root root ... grav.ini`. This configuration is functional but feel free to adapt it to your liking. E.g. you might like to change `php-set = date.timezone=` to your preferred timezone.

#### systemd service

The package [uwsgi](https://archlinux.org/packages/?name=uwsgi) provides a template unit file (`uwsgi@.service`). The instance ID (here *grav*) is used to pick up the right configuration file. So we [start/enable](Help/Reading.md#control-of-systemd-units) `uwsgi@grav.service`.

In case you have more than a few (e.g. 2) services started like this and get the impression this is a waste of resource you might consider using [emperor mode](https://uwsgi-docs.readthedocs.io/en/latest/Emperor.html).

### FPM

In case you opt to use *FPM* as your application server install [php-fpm](https://archlinux.org/packages/?name=php-fpm) - preferrably as a dependent package (`--asdeps`).

You have to tweak its configuration a little bit.

#### php-fpm.ini

It is a good practice to run *FPM* with its own version of `php.ini`. You thus avoid cluttering the standard INI file (`/etc/php/php.ini`) with stuff only needed by *FPM*. There is a copy of a functional INI file in `/usr/share/webapps/grav/webserver-configs`. Copy it to `/etc/php`.

```
# cp /usr/share/webapps/grav/webserver-configs/php-fpm.ini /etc/php
```

Make sure it is owned and only writeable by root. Something along `-rw-r--r-- 1 root root ... php-fpm.ini`. Feel free to customize the configuration as you see fit.

#### grav.conf

You have to create a so called *pool file* for *FPM*. It is responsible for spawning a dedicated *FPM* process for the Grav application. Copy the version provided by the [grav](https://aur.archlinux.org/packages/grav/) (AUR) package.

```
# cp /usr/share/webapps/grav/webserver-configs/php-fpm.d/grav.conf /etc/php/php-fpm.d
```

Again make sure this pool file is owned and only writeable by root (i.e. `-rw-r--r-- 1 root root ... grav.conf`). You may tweak some settings (especially `pm...` and `php_admin_value[date.timezone]` to your liking.

> **Tip:** The package [php-fpm](https://archlinux.org/packages/?name=php-fpm) comes with its own pool file `www.conf` that is of little use here. A good approach to get rid of it is to rename it to `www.conf.package` and create a file `www.conf` with only comment lines (lines starting with a semicolon). This way `www.conf` becomes a no-op. It is also not overwritten during installation of a new version of [php-fpm](https://archlinux.org/packages/?name=php-fpm). Instead a file `www.conf.pacnew` is created. You can compare this against `www.conf.package` to see if anything significant has changed in the pool file that you may have to reproduce in `grav.conf`. Do not forget to rename `www.conf.pacnew` to `www.conf.package` at the end of this procedure.

#### systemd service

*FPM* is run as a systemd service. You have to modify the service configuration to be able to run Grav. This is best achieved by means of a [drop-in file](Systemd.md#drop-in-files).

`/etc/systemd/system/php-fpm.service.d/override.conf`
```
[Service]
ExecStart=
ExecStart=/usr/bin/php-fpm --nodaemonize --fpm-config /etc/php/php-fpm.conf --php-ini /etc/php/php-fpm.ini
ReadWritePaths=/etc/webapps/grav/config
PrivateTmp=false
```

The drop-in file has three purposes.

- It replaces the `ExecStart` line by a start command that uses the `php-fpm.ini` covered in the previous section.
- It explicitly enables read/write access on `/etc/webapps/grav/config` that would otherwise be inhibited by `ProtectSystem=full` in `/usr/lib/systemd/system/php-fpm.service`.
- It disables the `PrivateTmp` option set in `/usr/lib/systemd/system/php-fpm.service` as this does not work together with `php_admin_value[open_basedir] =  …:/var/tmp/$pool:…` in `/etc/php/php-fpm.d/grav.conf`.

Do not forget to [start/enable](Help/Reading.md#control-of-systemd-units) `php-fpm.service`.

## Web server

There is an abundance of web servers you can choose from. Whatever option you finally choose you have to keep in mind that the Grav application needs to be run with its own system user *grav*. So you probably need to forward your requests to one of the above mentioned application servers.

> **Warning:** Some of the web server specific sample files provided in `/usr/share/webapps/grav/webserver-configs` (except `nginx.conf`) might be outdated.

### nginx

Configuration of *nginx* is way beyond the scope of this article. See the relevant [article](Nginx.md) for further information. The package [grav](https://aur.archlinux.org/packages/grav/) (AUR) comes with a sample configuration file `/usr/share/webapps/grav/webserver-configs/nginx.conf`. This file is not functional as is. Use it as a starting point for your own configuration. Most likely you will have to copy it into `/etc/nginx/sites-available` with an appropriate name and create the corresponding symbolic link in `/etc/nginx/sites-enabled`.

The sample file assumes you are using SSL/TLS and some ACME client (e.g. [Certbot](Certbot.md)) to get your certificates. [OCSP stapling](https://en.wikipedia.org/wiki/OCSP_stapling) is not configured.

Things you might have to adapt (not exhaustive):

- Your server name (`server_name` clauses 2x), i.e. the server part of the URL your Grav installation will be reachable with.
- The name of the certificate and key you use for SSL / TLS.
- If and where you want an access log written to.
- The location where [Certbot](Certbot.md) (or any other ACME client) will put the domain verification challenges.
- The path under which your Grav installation will be reachable. (The part right to the server name & port section in the URL.)
- What application server (uWSGI or FPM) you are using, i.e. how and where nginx will pass requests that need to trigger some PHP code.

There is no need to install any additional modules since nginx natively supports both protocols FastCGI and uwsgi.

Grav's [documentation](https://learn.getgrav.org/17/webservers-hosting/servers/nginx) also covers setting up Grav with nginx. But be aware that the instructions are Ubuntu / Debian centric and do not mention uWSGI.

### Apache HTTP Server

Unfortunately upstream Grav does not provide a sample configuration file for [Apache HTTP Server](Apache_HTTP_Server.md). At least there is a [section](Apache_HTTP_Server.md#using-php-fpm-and-mod_proxy_fcgi) in this wiki about how to integrate Apache with PHP by means of FPM and mod_proxy_fcgi. uWSGI's [documentation](https://uwsgi-docs.readthedocs.io/en/latest/Apache.html) has some information about how to integrate Apache with PHP by means of uWSGI and mod_proxy_uwsgi. Mind that the [apache](https://archlinux.org/packages/?name=apache) package comes with both modules mod_proxy_fcgi and mod_proxy_uwsgi. They need to be loaded as required.

## Plugins

A lot of Grav's power comes from the large [set of plugins](https://getgrav.org/downloads/plugins) that can be installed. Just follow the [instructions](https://learn.getgrav.org/17/plugins/plugin-install) on Grav's documentation how to install plugins.

> **Note:** When installing plugins from the command line make sure to perform these commands as user *grav*. E.g.
> ```
> # runuser -u grav -- bin/gpm install admin
> ```
>
> Otherwise you will sooner or later run into permission issues.

Currently there are no *grav-plugin-...* packages that allow installing plugins via `pacman`. This will probably not change in the foreseeable future.

## Content

See the extensive [documentation](https://learn.getgrav.org/17/content) on Grav's website on how to create content with this CMS.

### Skeletons

Chances are the big empty board named Grav appears too intimidating to you. In this case you may want to use one of the many [skeletons](https://getgrav.org/downloads/skeletons) as a starting point. Skeletons are prefabricated bundles of Grav itself, some plugins, a theme and some sample content that give you some bits and pieces to play around with. Skeletons are supposed to be installed instead of a bare Grav installation. Unfortunately this makes it impossible to use a skeleton together with the [grav](https://aur.archlinux.org/packages/grav/) (AUR) package.

With a bit of fiddling you can import the content of an arbitrary skeleton into your existing Grav installation.

> **Warning:** The following procedure will overwrite your current content. If you want to step back make backups of the directories `/var/lib/grav/user` and `/etc/webapps/grav/config`.

1. Download the desired skeleton.
2. Extract the `user` directory:
   ```
   # bsdtar -xf grav-skeleton-blahblah.zip user
   ```
3. Replace the directories `pages`, `plugins` and `themes` in `/var/lib/grav/user` with the corresponding directories from the extracted `user` directory.
4. Fix ownership and permissions
   ```
   # chown -R grav:http /var/lib/grav/user/{pages,plugins,themes}
   # chmod -R 640 /var/lib/grav/user/{pages,plugins,themes}
   # find /var/lib/grav/user/{pages,plugins,themes} -type d -exec chmod 750 {} \;
   ```
5. Replace the configuration files `site.yaml` `system.yaml` in `/etc/webapps/grav/config` with the corresponding files from the extracted `user/config`.
6. Fix ownership and permissions
   ```
   # chown grav:grav /etc/webapps/grav/config/{site,system}.yaml
   # chmod 644 /etc/webapps/grav/config/{site,system}.yaml
   ```

## Migrating from v1.6 to v1.7

> **Note:** Migrating from earlier versions (\< 1.7) of the package has been poorly tested (due to technical reasons). Please help to improve this section.

Migrating from earlier package versions (\< 1.7) will most likely require manual intervention. Errors may happen. So **backup your data** before trying an upgrade from earlier version! This comprises at least the `/usr/share/webapps/grav/user` directory.

The upgrade will probably fail right away with lots of error messages complaining about files already existing under `/usr/share/webapps/grav/vendor`. Just delete this directory.

Since the last package of version 1.6 (v1.6.28, 2020-11-18) [php](https://archlinux.org/packages/?name=php) has been upgraded from version 7 to 8. This may render some of your plugins non-functional.

Grav v1.7 has become stricter in many ways. See Grav's [migration guide](https://learn.getgrav.org/17/advanced/grav-development/grav-17-upgrade-guide) about details.

Do not try to tweak your setup to use system user *http* as used to be. For good reasons Arch Linux' [web application package guidelines](https://wiki.archlinux.org/title/Web_application_package_guidelines) dictates to use a dedicated system user (here *grav*) to run the application.

Probably the best migration strategy is to backup the `/usr/share/webapps/grav/user` directory, uninstall Grav and all [dependent packages](https://wiki.archlinux.org/title/Pacman/Tips_and_tricks#Removing_unused_packages_%28orphans%29), remove all remnants of the Grav installation (including all Grav specific configurations with your web server and application server), update your system (including PHP) and then install Grav from scratch. When everything is set up and your server successfully presents Grav's default page you can start to restore your previous content.

## Upgrade

Upgrading Grav itself must exclusively be done by [pacman](https://wiki.archlinux.org/title/Pacman)!

> **Warning:** Do not try to upgrade Grav itself with `gpm` as described in Grav's [update documentation](https://learn.getgrav.org/17/basics/updates) or via the admin plugin. At best this will simply not work, at worst it will ruin your installation.

Unlike upgrading Grav itself, upgrading plugins and themes must be done with `gpm update` or via the admin plugin.

Also not recommended is to download Grav releases as ZIP archives directly from Grav's GitHub project site and copy around stuff in the filesystem. Only do so when you know exactly what you are doing.
