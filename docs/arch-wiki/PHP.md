---
title: "PHP"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/PHP"
license: "GFDL-1.3-or-later"
categories: ["Programming languages"]
revision: 888244
updated: "2026-10-18"
---

# PHP

**Related articles**

- [List of programming languages](List_of_programming_languages.md)

[PHP](https://en.wikipedia.org/wiki/PHP) is a widely-used general-purpose scripting language that is especially suited for Web development and can be embedded into HTML.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [php](https://archlinux.org/packages/?name=php) package.

Due to application software that cannot use the [latest](https://php.net/) PHP version, you may install [php-legacy](https://archlinux.org/packages/?name=php-legacy) alongside. That package provides the oldest still [supported](https://www.php.net/supported-versions.php) (at least Security Support) PHP branch and must be configured within the applications that require it.

You can find older and pinned versions of PHP in the [Arch User Repository](https://wiki.archlinux.org/title/Arch_User_Repository) (AUR):

- [php83](https://aur.archlinux.org/packages/php83/) (AUR),
- [php82](https://aur.archlinux.org/packages/php82/) (AUR),
- [php81](https://aur.archlinux.org/packages/php81/) (AUR),
- [php80](https://aur.archlinux.org/packages/php80/) (AUR),
- [php74](https://aur.archlinux.org/packages/php74/) (AUR),
- [php56](https://aur.archlinux.org/packages/php56/) (AUR).

Those are binary builds using the [openSUSE Build Service](https://build.opensuse.org/project/show/home:el:archphp).

## Running

While PHP can be run standalone, it is typically used with web servers. That requires installing additional packages and editing configuration files. For common setups, see the following:

- [Apache HTTP Server#PHP](Apache_HTTP_Server.md#php)
- [nginx#PHP implementation](Nginx.md#php-implementation)
- [lighttpd#PHP](Lighttpd.md#php)
- [Hiawatha#CGI](Hiawatha.md#cgi)

To run PHP scripts as plain CGI, you need the [php-cgi](https://archlinux.org/packages/?name=php-cgi) package.

## Configuration

The main PHP configuration file is well-documented and located at `/etc/php/php.ini`.

- It is recommended to set your timezone ([list of timezones](https://secure.php.net/manual/en/timezones.php)) like this:

`/etc/php/php.ini`
```
date.timezone = Europe/Berlin
```

- If you want to display errors to debug your PHP code, change `display_errors` to `On` in `/etc/php/php.ini`:

`/etc/php/php.ini`
```
display_errors = On
```

- The [open_basedir](https://php.net/open-basedir) directive limits the paths that can be accessed by PHP, thus increasing security at the expense of potentially interfering with normal program execution. Starting with PHP 7.0, it is [no longer set by default](https://archlinux.org/news/php-70-packages-released/) to more closely match upstream so users who wish to use it must configure it manually. All symbolic links are resolved, so it is not possible to avoid this restriction with a symlink. The default Arch packages for certain webapps like `nextcloud` & `phpmyadmin` installs the webapps under `/usr/share/webapps` and creates a symlink pointing to the actual configuration files for those webapps under `/etc/webapps`. So, if you are setting up `open_basedir`, make sure both those folders listed are in the `open_basedir`. This will obviously be different for webapps installed in other locations. Example:

`/etc/php/php.ini`
```
open_basedir = /srv/http/:/var/www/:/home/:/tmp/:/var/tmp/:/var/cache/:/usr/share/pear/:/usr/share/webapps/:/etc/webapps/
```

## Extensions

A number of commonly used PHP extensions can also be found in the official repositories:

```
$ pacman -Ss php-
```

> **Tip:** Instead of editing `/etc/php/php.ini`, an extension may be enabled/configured in the `/etc/php/conf.d` directory instead (e.g. `/etc/php/conf.d/imagick.ini`)

Existing extensions are located in `/usr/lib/php/modules` directory.

For example, to enable the `ext-iconv` extension:

`/etc/php/conf.d/extensions.ini`
```
extension=iconv
```

Extensions for current and older versions of PHP are also available in the [AUR](https://wiki.archlinux.org/title/Arch_User_Repository) under prefixes like *php-* and *php56-*, e.g. [php-imagick](https://archlinux.org/packages/?name=php-imagick), [php-redis](https://archlinux.org/packages/?name=php-redis), [php56-mcrypt](https://aur.archlinux.org/packages/php56-mcrypt/) (AUR).

### gd

For [php-gd](https://archlinux.org/packages/?name=php-gd) uncomment the line in `/etc/php/php.ini`:

`/etc/php/php.ini`
```
extension=gd
```

### Imagemagick

[Install](Help/Reading.md#installation-of-packages) the [imagemagick](https://archlinux.org/packages/?name=imagemagick) package and install one of the listed PHP extension library.

Install [php-imagick](https://archlinux.org/packages/?name=php-imagick), it will create the file `/etc/php/conf.d/imagick.ini` to configure the extension.

If you want imagemagick to have SVG support, e.g. for nextcloud, then install [librsvg](https://archlinux.org/packages/?name=librsvg) as a dependency.

#### PECL

Make sure the [php-pear](https://aur.archlinux.org/packages/php-pear/) (AUR) package has been installed:

```
# pecl install imagick
```

Create a `/etc/php/conf.d/imagick.ini` and enable the extension:

`/etc/php/conf.d/imagick.ini`
```
extension=imagick
```

### Multithreading

If you wish to have POSIX multi-threading you will need the [parallel](https://pecl.php.net/package/parallel) extension. To install the extension using `pecl` you are required to use a compiled version of PHP with the thread safety support flag `--enable-maintainer-zts`. Currently the most clean way to do this would be to rebuild the original package with the flag. Instruction can be found on the [PHP pthreads extension](PHP/pthreads_extension.md) page.

### PCNTL

PCNTL allows you to create process directly into the server side machine. While this may seen as something you would want, it also gives PHP the power to mess things up really badly. So it is a PHP extension that cannot be loaded like other more convenient extension. This is because of the great power it gives to PHP. To enable it PCNTL has to be compiled into PHP.

The php package on Arch Linux is currently built with "--enable-pcntl", so that it should be available by default.

### MySQL/MariaDB

Install and configure MySQL/MariaDB as described in [MariaDB](MariaDB.md).

Uncomment [the following lines](https://secure.php.net/manual/en/mysqlinfo.api.choosing.php) in `/etc/php/php.ini`:

`/etc/php/php.ini`
```
extension=pdo_mysql
extension=mysqli
```

> **Note:** `extension=mysql` was [removed](https://secure.php.net/manual/en/migration70.removed-exts-sapis.php) in PHP 7.0.

You can add minor privileged MySQL users for your web scripts. You might also want to edit `/etc/my.cnf.d/server.cnf` and add in *mysqld* section `skip-networking` line so the MySQL server is only accessible by the localhost, as per [MariaDB#Enable access locally only via Unix sockets](MariaDB.md#enable-access-locally-only-via-unix-sockets). You have to restart MySQL for changes to take effect.

### Redis

Install and configure [Redis](Valkey.md), then install [php-redis](https://archlinux.org/packages/?name=php-redis).

Uncomment the line of the package, e.g. `/etc/php/conf.d/redis.ini`. Also ensure that the igbinary extension is enabled (also uncommented) in `/etc/php/conf.d/igbinary.ini`

### PostgreSQL

Install and configure [PostgreSQL](PostgreSQL.md), then install the [php-pgsql](https://archlinux.org/packages/?name=php-pgsql) package and uncomment the following lines in `/etc/php/php.ini`:

`/etc/php/php.ini`
```
extension=pdo_pgsql
extension=pgsql
```

### Sqlite

Install and configure [SQLite](SQLite.md), then install the [php-sqlite](https://archlinux.org/packages/?name=php-sqlite) package and uncomment the following lines in `/etc/php/php.ini`:

`/etc/php/php.ini`
```
extension=pdo_sqlite
extension=sqlite3
```

### XDebug

XDebug allows you to easily debug (using modified var_dump function), profile, or trace PHP code.

Install [xdebug](https://archlinux.org/packages/?name=xdebug) and uncomment the following line in `/etc/php/conf.d/xdebug.ini`:

`/etc/php/conf.d/xdebug.ini`
```
zend_extension=xdebug.so
```

You can configure what XDebug does by adding a [xdebug.mode](https://xdebug.org/docs/install#mode) line to the same file. By default, it is set to `xdebug.mode=develop`.

> **Note:** To always attempt to start a remote debugging session and connect to a debugging client it is also necessary to set `xdebug.remote_autostart=on`. For Xdebug 3 the default port is 9003, to change it set `xdebug.remote_port=9000`

### Snuffleupagus

Install [php-snuffleupagus](https://archlinux.org/packages/?name=php-snuffleupagus), uncomment the two lines in `/etc/php/conf.d/snuffleupagus.ini`, and put the path to the `snuffleupagus.rules` file in the second line:

`/etc/php/conf.d/snuffleupagus.ini`
```
extension=snuffleupagus.so
sp.configuration_file=/etc/php/conf.d/snuffleupagus.rules
```

## Caching

There are two kinds of caching in PHP: *opcode*/*bytecode* caching and *userland*/*user data* caching. Both allow for substantial gains in applications speed, and therefore should be enabled wherever possible.

- [Zend OPCache](https://en.wikipedia.org/wiki/Zend_Opcache) provides only *opcode* caching.
- [APCu](https://github.com/krakjoe/apcu/) provides only *userland* caching.

### OPcache

OPcache comes bundled with the standard PHP distribution and is enabled by default since version 8.5 (November 2025). A list of its options and suggested settings can be found in its [official entry](https://secure.php.net/manual/en/book.opcache.php) on the PHP website.

> **Warning:** If you choose to apply the [suggested settings](https://secure.php.net/manual/en/opcache.installation.php#opcache.installation.recommended) its manual offers, be sure to read carefully [the first comment](https://secure.php.net/manual/en/opcache.installation.php#114567) below those instructions as well. In some configurations those settings result in errors such as `zend_mm_heap corrupted` being produced.

### APCu

APCu can be installed with the [php-apcu](https://archlinux.org/packages/?name=php-apcu) package. You can then enable it by uncommenting the following line in `/etc/php/conf.d/apcu.ini`, or adding it to your [PHP configuration file](PHP.md#configuration):

`/etc/php/php.ini`
```
extension=apcu
```

> **This article or section is out of date.** **Reason:** The linked INSTALL file was removed and instead points to the [online documentation](https://www.php.net/apcu) (Discuss in [Talk:PHP](https://wiki.archlinux.org/title/Talk:PHP))

Its author recommends a few [suggested settings](https://github.com/krakjoe/apcu/blob/b68953ccbc1a5234c2caf8ed5800afd222270948/INSTALL), among which:

- `apc.enabled=1` and `apc.shm_size=32M` are not really required as they represent the [default values](https://secure.php.net/manual/en/apcu.configuration.php);
- `apc.ttl=7200` on the other hand seems [rather beneficial](https://secure.php.net/manual/en/apcu.configuration.php#ini.apcu.ttl);
- finally, `apc.enable_cli=1`, which although [not recommended](https://secure.php.net/manual/en/apcu.configuration.php#ini.apcu.enable-cli) by the manual may be required by some software such as [ownCloud](https://github.com/owncloud/core/issues/17329#issuecomment-119248944).

> **Tip:** You can add those settings either to APCu's own `/etc/php/conf.d/apcu.ini` **or** directly to your [PHP configuration file](PHP.md#configuration). Just make sure not to enable the extension twice as it will result in errors being diplayed in the system logs.

## Development tools

- **[Visual Studio Code](Visual_Studio_Code.md)** — Code Editor for programming PHP and other languages.
  <https://code.visualstudio.com/> || [code](https://archlinux.org/packages/?name=code)

- **[Eclipse](Eclipse.md) PDT** — The PHP variant of Eclipse.
  <https://www.eclipse.org/pdt/> || [eclipse-php-bin](https://aur.archlinux.org/packages/eclipse-php-bin/) (AUR)

- **Komodo** — IDE with good integration for PHP+HTML+JavaScript.
  <http://komodoide.com/> || [komodo-ide](https://aur.archlinux.org/packages/komodo-ide/) (AUR), editor only: [komodo-edit](https://aur.archlinux.org/packages/komodo-edit/) (AUR)

- **[Netbeans](Netbeans.md)** — IDE for many languages including PHP. Includes features like debugging, refactoring, code templating, autocomplete, XML features, and web design and development functionalities.
  <https://netbeans.org/> || [netbeans](https://archlinux.org/packages/?name=netbeans)

- **[JetBrains PhpStorm](https://en.wikipedia.org/wiki/PhpStorm)** — Commercial, cross-platform IDE for PHP built on JetBrains' IntelliJ IDEA platform. You can get a free license for education from Jetbrains.[\[1\]](https://www.jetbrains.com/student/).
  <https://www.jetbrains.com/phpstorm/> || [phpstorm](https://aur.archlinux.org/packages/phpstorm/) (AUR), 30-day trial: [phpstorm-eap](https://aur.archlinux.org/packages/phpstorm-eap/) (AUR)

## Commandline tools

### Composer

[Composer](https://getcomposer.org/) is a dependency manager for PHP. It can be installed with the [composer](https://archlinux.org/packages/?name=composer) package.

#### Allow user-wide installations

To allow global package installations for the current [user](Users_and_groups.md) (e.g. `$ composer global require "package/name"`), you may want to specify a default location by using an [environment variable](Environment_variables.md):

```
PATH="$HOME/.config/composer/vendor/bin:$PATH"
```

#### Usage with php-legacy

Some applications may require [php-legacy](https://archlinux.org/packages/?name=php-legacy), but by default, `composer` runs with the latest version of PHP. Thus, in order to use the legacy version instead, one must replace `composer` with `php-legacy /usr/bin/composer` in their scripts, makefiles and other applicable locations. An example of this is when building [Nextcloud](Nextcloud.md) apps.

### Others

- **Box** — An application for building and managing Phars.
  <https://box-project.github.io/box2/> || [php-box](https://aur.archlinux.org/packages/php-box/) (AUR)

- **PHP Depend** — A software metrics tool for PHP.
  <https://pdepend.org/> || [pdepend](https://aur.archlinux.org/packages/pdepend/) (AUR)

- **PHP Coding Standards Fixer** — A PSR-1 and PSR-2 Coding Standards fixer for your code.
  <https://github.com/FriendsOfPHP/PHP-CS-Fixer> || [php-cs-fixer](https://aur.archlinux.org/packages/php-cs-fixer/) (AUR)

- **PHP CodeSniffer** — Tokenizes PHP, JavaScript and CSS files and detects violations of a defined set of coding standards.
  <https://pear.php.net/package/PHP_CodeSniffer/> || [php-codesniffer](https://aur.archlinux.org/packages/php-codesniffer/) (AUR)

- **phpcov** — A command-line frontend for the PHP_CodeCoverage library.
  <https://github.com/sebastianbergmann/phpcov> || [phpcov](https://aur.archlinux.org/packages/phpcov/) (AUR)

- **phpDox** — A documentation generator for PHP projects, including, but is not limited to, API documentation.
  <http://phpdox.de/> || [phpdox](https://aur.archlinux.org/packages/phpdox/) (AUR)

- **PHPLoc** — A tool for quickly measuring the size of a PHP project.
  <https://github.com/sebastianbergmann/phploc/> || [phploc](https://aur.archlinux.org/packages/phploc/) (AUR)

- **PhpMetrics** — Provides various metrics about PHP projects.
  <https://www.phpmetrics.org/> || [phpmetrics](https://aur.archlinux.org/packages/phpmetrics/) (AUR)

- **PHPUnit** — A programmer-oriented testing framework for PHP.
  <https://phpunit.de> || [phpunit](https://aur.archlinux.org/packages/phpunit/) (AUR)

- **Producer** — A command-line quality-assurance tool to validate, and then release, your PHP library package.
  <http://getproducer.org/> || [producer](https://aur.archlinux.org/packages/producer/) (AUR)

## Troubleshooting

### PHP Fatal error: Class 'ZipArchive' not found

Ensure the zip extension is enabled.

`/etc/php/php.ini`
```
extension=zip
```

### /etc/php/php.ini not parsed

If your `php.ini` is not parsed, the ini file is named after the sapi it is using. For instance, if you are using uwsgi, the file would be called `/etc/php/php-uwsgi.ini`. If you are using cli, it is `/etc/php/php-cli.ini`.

### PHP Warning: PHP Startup: *\<module>*: Unable to initialize module

When running `php`, this error indicates that the aforementioned module is out of date. This will rarely happen in Arch Linux, since maintainers make sure core PHP and all modules be only available in compatible versions.

This might happen in conjunction with a module compiled from the [AUR](https://wiki.archlinux.org/title/Arch_User_Repository). You usually could confirm this by looking at the dates of the files `/usr/lib/php/modules/`.

To fix, find a compatible update for your module, probably by looking up the [AUR](https://wiki.archlinux.org/title/Arch_User_Repository) using its common name.

If it applies, flag the outdated [AUR](https://wiki.archlinux.org/title/Arch_User_Repository) package as *outdated*.

### Permission denied issues when using php-fpm

There is a default [AppArmor](AppArmor.md) php-fpm profile which prohibits *php-fpm* from accessing files outside system paths. You may need to manually allow access to your custom web path by [creating](Help/Reading.md#append-add-create-edit) `/etc/apparmor.d/local/php-fpm`:

`/etc/apparmor.d/local/php-fpm`
```
/path/to/my/web/path/** rw,
```

## See also

- [Arch Linux PHP legacy package announcement](https://archlinux.org/news/php-82-update-and-introduction-of-legacy-branch/)
