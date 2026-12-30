---
title: "Apache HTTP Server/mod fcgid"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Apache_HTTP_Server/mod_fcgid"
license: "GFDL-1.3-or-later"
aliases: ["Apache and FastCGI"]
categories: ["Web server"]
revision: 858935
updated: "2025-12-26"
---

# Apache HTTP Server/mod fcgid

[mod_fcgid](https://httpd.apache.org/mod_fcgid/) is a FastCGI module for Apache with a GPL license.

[apache](https://archlinux.org/packages/?name=apache) 2.4 now provides an official module, [mod_proxy_fcgi](https://httpd.apache.org/docs/2.4/mod/mod_proxy_fcgi.html). See [configuration example for php-fpm](https://wiki.apache.org/httpd/PHP-FPM) and [Apache HTTP Server#Using php-fpm and mod_proxy_fcgi](../Apache_HTTP_Server.md#using-php-fpm-and-mod_proxy_fcgi).

## Installation

[Install](../Help/Reading.md#installation-of-packages) the [mod_fcgid](https://aur.archlinux.org/packages/mod_fcgid/) (AUR) package.

## Usage

First you need to load the fastcgi module. Make sure that the following present and uncommented:

`httpd.conf`
```
LoadModule fcgid_module modules/mod_fcgid.so
```

Then you need to tell Apache when to use FastCGI.

For example you can ask Apache to treat all .fcgi files as fastcgi applications:

`httpd.conf`
```
<IfModule fcgid_module>
  AddHandler fcgid-script .fcgi # you can put whatever extension you want
</IfModule>
```

Remember that standard CGI restrictions apply, files must be in an ExecCGI enabled directory to execute.

## Troubleshooting

It does not work? Apache error log (`/var/log/httpd/error_log`) should help you find the problem.

## See also

- [lighttpd#FastCGI](../Lighttpd.md#fastcgi)
- [Apache HTTP Server#Using php-fpm and mod_proxy_fcgi](../Apache_HTTP_Server.md#using-php-fpm-and-mod_proxy_fcgi)
