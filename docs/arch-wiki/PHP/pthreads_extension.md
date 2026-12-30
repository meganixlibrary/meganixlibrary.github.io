---
title: "PHP/pthreads extension"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/PHP/pthreads_extension"
license: "GFDL-1.3-or-later"
aliases: ["PHP pthreads extension"]
categories: ["Programming languages"]
revision: 839748
updated: "2025-07-01"
---

# PHP/pthreads extension

If you wish to have POSIX multi-threading you will need the pthreads extension (or the parallel extension for PHP 7.4+). To install the [pthreads](https://pecl.php.net/package/pthreads) or [parallel](https://pecl.php.net/package/parallel) extension using `pecl` you are required to use a compiled version of [PHP](../PHP.md) with the thread safety support flag `--enable-zts` for PHP 8, or `--enable-maintainer-zts` for PHP 7.

Check what packages depend on the [php](https://archlinux.org/packages/?name=php) package, for example:

`$ pacman -Qii php`
```
:: php-apache: requires php
:: php-apcu: requires php
:: php-pear: requires php
```

[Uninstall](https://wiki.archlinux.org/title/Pacman#Removing_packages) all those including *php*.

Use the [ABS](https://wiki.archlinux.org/title/Arch_build_system) to acquire the build files for each of them, [modify](../Help/Reading.md#append-add-create-edit) the `PKGBUILD` in their folder to add `--enable-zts`, next to the other extensions. It should look like:

```
...
--with-xsl=shared \
--with-zip=shared \
--with-zlib \
--enable-zts
...
```

Make the new packages with [makepkg](https://wiki.archlinux.org/title/Makepkg), then install the rebuild version of the packages you had previously removed:

```
# pacman -U \
php-version-release-x86_64.pkg.tar.zstd \
php-apache-version-release-x86_64.pkg.tar.zstd \
php-pear-version-release-x86_64.pkg.tar.zstd \
```

On some versions of PHP, [php-pear](https://aur.archlinux.org/packages/php-pear/) (AUR) is missing and it is needed to run `pecl`. As adding `--with-pear` in the file above does not solve it, you will need to [install](../Help/Reading.md#installation-of-packages) it separately.

Then install pthreads:

```
$ pecl install pthreads
```

or install parallel for recent PHP versions:

```
$ pecl install parallel
```

If you installed parallel, you will need to edit `/etc/php/php.ini` and add the `parallel` extension, it should look like:

```
...
;extension=odbc
;zend_extension=opcache
extension=parallel
;extension=pdo_dblib
...
```

Install the [php-apcu](https://archlinux.org/packages/?name=php-apcu) package for APC support back.
