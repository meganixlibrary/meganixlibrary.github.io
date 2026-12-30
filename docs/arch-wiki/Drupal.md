---
title: "Drupal"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Drupal"
license: "GFDL-1.3-or-later"
categories: ["Content management systems"]
revision: 886623
updated: "2026-10-02"
---

# Drupal

**Related articles**

- [LAMP](Category/Web_applications.md)
- [LAPP](PostgreSQL.md)
- [LASP](SQLite.md)
- [MySQL](MySQL.md)
- [PostgreSQL](PostgreSQL.md)
- [SQLite](SQLite.md)
- [Sendmail](Sendmail.md)
- [PostFix](Postfix.md)
- [Exim](Exim.md)

"Drupal is a free and open source content management system (CMS) and Content Management framework (CMF) written in PHP and distributed under the GNU General Public License." - [Wikipedia](https://en.wikipedia.org/wiki/Drupal)

This article describes how to setup Drupal and configure [Apache HTTP Server](Apache_HTTP_Server.md), [MySQL](MySQL.md) or [PostgreSQL](PostgreSQL.md), [PHP](PHP.md), and [Postfix](Postfix.md) to work with it. It is assumed that you have some sort of [LAMP](Category/Web_applications.md) (Linux, Apache, MySQL, PHP), LAPP (Linux, Apache, PostgreSQL, PHP) or LASP (Linux, Apache, SQLite, PHP) server already setup.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [drupal](https://archlinux.org/packages/?name=drupal) package.

## Configuration

### PHP

Edit `/etc/php/php.ini`:

- To enable support for image manipulation uncomment the line `extension=gd`

For database support enable a PDO extension for your database:

- To enable support for [SQLite](SQLite.md) uncomment the line `extension=pdo_sqlite`
- To enable support for [MySQL](MySQL.md) uncomment the line `extension=pdo_mysql`
- To enable support for [PostgreSQL](PostgreSQL.md) uncomment the line `extension=pdo_pgsql`

Apache will fail to start with an error finding php_admin_value. The instructions below fix this:

[Install](Help/Reading.md#installation-of-packages) the [php-apache](https://archlinux.org/packages/?name=php-apache) package.

In `/etc/httpd/conf/httpd.conf`, comment the line:

```
#LoadModule mpm_event_module modules/mod_mpm_event.so
```

and uncomment the line:

```
LoadModule mpm_prefork_module modules/mod_mpm_prefork.so
```

Place this at the end of the `LoadModule` list:

```
LoadModule php7_module modules/libphp7.so
AddHandler php7-script .php
```

Place this at the end of the `Include` list:

```
Include conf/extra/php7_module.conf
```

Restart `httpd.service` using [systemd](Systemd.md#using-units).

Apache will fail to start with an error finding open_basedir. The instructions below fix this:

In `/etc/php/php.ini`, uncomment and suffix `open_basedir` to look like this:

```
open_basedir = /etc/webapps
```

### Apache

Copy the example Apache configuration file:

```
# cp /etc/webapps/drupal/apache.example.conf /etc/httpd/conf/extra/drupal.conf
```

And include it at the bottom of `/etc/httpd/conf/httpd.conf`:

```
Include conf/extra/drupal.conf
```

In `/etc/httpd/conf/httpd.conf`, also uncomment the `LoadModule rewrite_module modules/mod_rewrite.so` line.

### Drupal

Edit `/usr/share/webapps/drupal/.htaccess` and replace `Require all denied` by `Require all granted`.

Finally, [restart](Help/Reading.md#control-of-systemd-units) Apache (`httpd.service`). You can now access the Drupal installation at <http://localhost/drupal> .

## Commandline tools

### Drush

[Drush](https://www.drush.org/) is a command line shell and Unix scripting interface for Drupal. Drush core ships with lots of useful commands for interacting with code like modules/themes/profiles. Similarly, it runs update.php, executes sql queries and DB migrations, and misc utilities like run cron or clear cache. Drush can be extended by 3rd party commandfiles. It can be installed with the [drush-launcher](https://aur.archlinux.org/packages/drush-launcher/) (AUR) package.

### Drupalconsole

[Drupalconsole](https://drupalconsole.com/) is a CLI tool to generate boilerplate code, interact and debug Drupal 8. It can be installed with the [drupalconsole](https://aur.archlinux.org/packages/drupalconsole/) (AUR) package.

### PHP-Codesniffer-Drupal

[PHP-Codesniffer-Drupal](https://www.drupal.org/project/coder) checks your Drupal code against coding standards and other best practices. It can be installed with the [php-codesniffer-drupal](https://aur.archlinux.org/packages/php-codesniffer-drupal/) (AUR) package.

## Tips and tricks

### Sending Mail

Drupal needs a Sendmail-compatible MTA like [Sendmail](Sendmail.md), [Postfix](Postfix.md) or [Exim](Exim.md) if you plan to send mail from your local setup. Alternatively there are multiple solutions to send mail via external mail servers through [SMTP](https://drupal.org/project/smtp) or other means like [PHPMailer](https://drupal.org/project/phpmailer). Use the [search page](https://www.drupal.org/search/site/mail) to find more possibilities.

### Scheduling with Cron

Drupal recommends running cron jobs hourly. Cron can be executed from the browser by visiting <http://localhost/drupal/cron>. It is also possible to run cron via script by copying the appropriate file from the "scripts" folder into `/etc/cron.hourly` and making it executable.

### Upload progress not enabled

Upon successful installation you may see the following message in the Status Report:

```
Your server is capable of displaying file upload progress, but does not have the required libraries. It is recommended to install the PECL uploadprogress library (preferred) or to install APC.
```

First, install the [php-pear](https://aur.archlinux.org/packages/php-pear/) (AUR) package. Next, use the **pecl** command to automatically download, compile and install the library:

```
# pecl install uploadprogress
```

Finally, add to `/etc/php/php.ini`:

```
extension=uploadprogress
```

and restart Apache.

## See also

- [Official Drupal documentation](https://www.drupal.org/documentation)
- [Simple guide to install Drupal on DDEV](https://www.drupal.org/docs/getting-started/installing-drupal/install-drupal-using-ddev-for-local-development)
