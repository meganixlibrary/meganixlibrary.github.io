---
title: "DokuWiki"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/DokuWiki"
license: "GFDL-1.3-or-later"
categories: ["Wiki software"]
revision: 881049
updated: "2026-07-09"
---

# DokuWiki

From its [website](https://www.dokuwiki.org/dokuwiki):

DokuWiki is a simple to use and highly versatile Open Source wiki software that doesn't require a database. It is loved by users for its clean and readable syntax. The ease of maintenance, backup and integration makes it an administrator's favorite. Built in access controls and authentication connectors make DokuWiki especially useful in the enterprise context and the large number of plugins contributed by its vibrant community allow for a broad range of use cases beyond a traditional wiki.

See upstream for the detailed list of [features](https://www.dokuwiki.org/features).

DokuWiki should work on any web server which supports PHP. As the requirements may change over time, you should consult the [requirements page](https://www.dokuwiki.org/requirements) for DokuWiki for additional details.

It is strongly recommend to read through the appropriate sections of [DokuWiki's security page](https://www.dokuwiki.org/security) for your web server. Most popular web servers are covered but there are generic instructions as well.

## Installation

The package in the [official repositories](https://wiki.archlinux.org/title/Official_repositories) unpacks DokuWiki at `/usr/share/webapps/dokuwiki` with the configuration files in `/etc/webapps/dokuwiki` and the data files in `/var/lib/dokuwiki/data`. It also changes the ownership of the relevant files to the "http" user. This should work fine for most popular web servers as packaged for Arch.

1. Install your web server of choice (e.g. [Apache HTTP Server](Apache_HTTP_Server.md), [nginx](Nginx.md) or [lighttpd](Lighttpd.md)) and configure it for [PHP](PHP.md). As mentioned above, DokuWiki has no need for a database server so you may be able to skip those steps when setting up your web server.
2. [Install](Help/Reading.md#installation-of-packages) the [dokuwiki](https://archlinux.org/packages/?name=dokuwiki) package.
3. Configure web server for dokuwiki (see section below)
4. With your web browser of choice, open http://\<your-server>/dokuwiki/install.php and continue the installation from there. For nginx the URL is http://\<your-server>/install.php.

Alternatively, if you would like to install from tarball, you can read from <https://www.dokuwiki.org/Install>. Generally the procedure is the same as above. Instead of using pacman, you will need to [download the tarball](https://www.splitbrain.org/projects/dokuwiki), unpack it to your server's document root (e.g. `/srv/http/dokuwiki`), and chown to the appropriate user (e.g. "http").

## Configuration

If you use [PHP's open_basedir](PHP.md#configuration), you need to include the dokuwiki directories `/etc/webapps/dokuwiki/` and `/var/lib/dokuwiki/`. For example:

`/etc/php/php.ini`
```
open_basedir = <other paths>:/etc/webapps/dokuwiki/:/var/lib/dokuwiki/
```

Also uncomment the following line.

`/etc/php/php.ini`
```
extension=gd
```

Dokuwiki needs this library for resizing images.

Then check that you have [php-gd](https://archlinux.org/packages/?name=php-gd) installed and restart `php-fpm.service`.

### Apache

The package should add the file `/etc/httpd/conf/extra/dokuwiki.conf` with the following contents:

`/etc/httpd/conf/extra/dokuwiki.conf`
```
Alias /dokuwiki /usr/share/webapps/dokuwiki
<Directory /usr/share/webapps/dokuwiki/>
    Options +FollowSymLinks
    AllowOverride All
    order allow,deny
    allow from all
    php_admin_value open_basedir "/tmp/:/usr/share/pear/:/usr/share/webapps/:/etc/webapps/dokuwiki/:/var/lib/dokuwiki/"
</Directory>
```

If you are running [Apache 2.4 or newer](https://httpd.apache.org/docs/2.4/upgrading.html), you will have to change the following lines:

`/etc/httpd/conf/extra/dokuwiki.conf`
```
    order allow,deny
    allow from all
```

to read:

`/etc/httpd/conf/extra/dokuwiki.conf`
```
    Require all granted
```

Include the newly created file in the Apache configuration by placing the following line at the end of `/etc/httpd/conf/httpd.conf`:

`/etc/httpd/conf/httpd.conf`
```
Include conf/extra/dokuwiki.conf
```

Make sure the folders `/etc/webapps/dokuwiki` and `/var/lib/dokuwiki` are owned by user and group "http". You may relocate these directories if you like as long as you update the references in `/etc/httpd/conf/extra/dokuwiki.conf` respectively. You should keep the reference to `/var/lib/dokuwiki/` for DokuWiki to find the plugins and tpl folder.

Afterwards [restart](Help/Reading.md#control-of-systemd-units) Apache.

Then finish the installation by running the *dokuwiki/install.php* script in your browser.

### lighttpd

Edit the `/etc/lighttpd/lighttpd.conf` file as per the [dokuwiki instructions](https://www.dokuwiki.org/install:lighttpd) (might contain updated information).

Make sure the modules `mod_access` and `mod_alias` are loaded. If not, load them by adding the following to `/etc/lighttpd/lighttpd.conf`:

```
server.modules += ("mod_access")
server.modules += ("mod_alias")
```

`mod_access` provides the `url.access-deny` command, which we are using from this point.

Under the line:

```
$HTTP["url"] =~ "\.pdf$" {
  server.range-requests = "disable"
}
```

add this:

```
# subdir of dokuwiki
# comprised of the subdir of the root dir where dokuwiki is installed
# in this case the root dir is the basedir plus /htdocs/
# Note: be careful with trailing slashes when uniting strings.
# all content on this example server is served from htdocs/ up.
#var.dokudir = var.basedir + "/dokuwiki"
var.dokudir = server.document-root + "/dokuwiki"

# make sure those are always served through fastcgi and never as static files
# deny access completly to these
$HTTP["url"] =~ "/(\.|_)ht" { url.access-deny = ( "" ) }
$HTTP["url"] =~ "^" + var.dokudir + "/(bin|data|inc|conf)/"  { url.access-deny = ( "" ) }
```

*These entries give some basic security to DokuWiki.* lighttpd does not use .htaccess files like Apache. You CAN install with out this, but I would NEVER recommend it.

Add alias somewhere in lighttpd or fastcgi conf file:

```
alias.url += ("/dokuwiki" => "/usr/share/webapps/dokuwiki/")
```

[Restart](Help/Reading.md#control-of-systemd-units) lighttpd.

### nginx

Ensure that [php-fpm](https://archlinux.org/packages/?name=php-fpm) is installed and [started](Help/Reading.md#control-of-systemd-units).

Add the following server block, but change the server name to your own and comment out the install.php block until you are done installing DokuWiki. This block assumes you use TLS. [\[1\]](https://www.dokuwiki.org/install:nginx)

`/etc/nginx/nginx.conf`
```
    server {
        listen 443 ssl;
        listen [::]:443 ssl;
        http2 on;
        server_name wiki.example.com;
         
        root /usr/share/webapps/dokuwiki;
        index doku.php;

        #Remember to comment the below out when you are installing DokuWiki, and uncomment it when you are done.
        location ~ /(data/|conf/|bin/|inc/|install.php) { deny all; } # secure Dokuwiki

        location ~^/\.ht { deny all; } # also secure the Apache .htaccess files
        location @dokuwiki {
            #rewrites "doku.php/" out of the URLs if you set the userewrite setting to .htaccess in dokuwiki config page
            rewrite ^/_media/(.*) /lib/exe/fetch.php?media=$1 last;
            rewrite ^/_detail/(.*) /lib/exe/detail.php?media=$1 last;
            rewrite ^/_export/([^/]+)/(.*) /doku.php?do=export_$1&id=$2 last;
            rewrite ^/(.*) /doku.php?id=$1&$args last;
        }

        location / { try_files $uri $uri/ @dokuwiki; }
        location ~ \.php$ {
            try_files $uri =404;
            fastcgi_pass unix:/run/php-fpm/php-fpm.sock;
            fastcgi_index index.php;
            include fastcgi.conf;
        }

    }
```

[Restart](Help/Reading.md#control-of-systemd-units) nginx.

### Enable upload and displaying of SVG files

DokuWiki supports SVG files but has them disabled by default.

If you wish to enable them, create the following file:

`/etc/webapps/dokuwiki/mime.local.conf`
```
svg image/svg+xml
```

This has security implications - [see here](https://github.com/splitbrain/dokuwiki/issues/1045#issuecomment-90226230)

## Post installation

### Cleaning up

**After configuring the server either remove the install.php file or make sure it is made inaccessible in your webserver configuration!**

```
 # rm /usr/share/webapps/dokuwiki/install.php
```

### Installing plugins

Many community created plugins can be found [here](https://www.dokuwiki.org/plugins)

They can be added through the web interface (as well as updated) through the Admin menu. Some plugins cannot be downloaded, if they go over ssl (e.g. git).

### Backing up

It is very trivial to backup DokuWiki, since there is no database. All pages are in plain text, and require only a simple tar, or [rsync](Rsync.md).

A quick breakdown of the directories of interest in the current (20180422_a-1) version:

```
 /usr/share/webapps/dokuwiki/data/  =>  All User Created Data
 /usr/share/webapps/dokuwiki/conf/  =>  Configuration settings
```

This may change in future releases, please consult the [DokuWiki Backup FAQ](https://www.dokuwiki.org/faq:backup) for verification.

## Further reading

The [DokuWiki main site](https://www.dokuwiki.org/) has all of the information and help that you could possibly need.
