---
title: "Roundcube"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Roundcube"
license: "GFDL-1.3-or-later"
categories: ["Mail server", "Web applications"]
revision: 886634
updated: "2026-10-02"
---

# Roundcube

[Roundcube](https://roundcube.net) is a full-featured, [PHP](PHP.md) web-based mail client.

## Installation

Install the [roundcubemail](https://archlinux.org/packages/?name=roundcubemail) package. Further you will need a database (e.g. [MariaDB](MariaDB.md)) and a [web server](List_of_applications/Internet/web-servers.md) with [PHP](PHP.md)-support.

## Configuration

### MariaDB

Here is an example on how you could setup a database for Roundcube with [MariaDB](MariaDB.md) called `roundcubemail` for the user `roundcube` identified by the password `password`:

`$ mysql -u root -p`
```
CREATE DATABASE `roundcubemail` DEFAULT CHARACTER SET `utf8` COLLATE `utf8_unicode_ci`;
CREATE USER `roundcube`@'localhost' IDENTIFIED BY 'password';
GRANT ALL PRIVILEGES ON `roundcubemail`.* TO `roundcube`@`localhost`;
\q
```

For any database you use, you will need to initialize the roundcubemail database tables. Here is an example of how to do this with [MariaDB](MariaDB.md):

```
$ mysql -u root -p roundcubemail < /usr/share/webapps/roundcubemail/SQL/mysql.initial.sql
```

### SQLite

A [SQLite](SQLite.md) DB will be created automatically by Roundcube. Ensure the file specified in the configuration is located in a basedir location. Consider adding `/var/lib/roundcubemail` to your basedir definition. This implies creating the directory and [chowning](File_permissions_and_attributes.md#changing-ownership) it to `http`.

### Other Databases

Roundcubemail has installation scripts for mssql, Oracle, and [PostgreSQL](PostgreSQL.md).

### Roundcube

Copy the example configuration file and adjust it to your configuration:

```
# cd /etc/webapps/roundcubemail/config
# cp config.inc.php.sample config.inc.php
# chown http:http config.inc.php
```

Set your mail server settings, and set `enable_installer` to enable the setup wizard:

`/etc/webapps/roundcubemail/config/config.inc.php`
```
$config['db_dsnw'] = 'mysql://roundcube:****@localhost/roundcubemail';
$config['imap_host'] = 'ssl://localhost:993';
$config['smtp_host'] = 'ssl://localhost:465';
$config['des_key'] = 'some_awesome_long_semi_random_string';
$config['enable_installer'] = true;
```

For roundcube to be able to detect mime-types from filename extensions you need to point it to a mime.types file. Apache usually comes with one.

```
# cp /etc/httpd/conf/mime.types /etc/webapps/roundcubemail/config/mime.types
# chown http:http /etc/webapps/roundcubemail/config/mime.types
```

`/etc/webapps/roundcubemail/config/config.inc.php`
```
$config['mime_types'] = RCUBE_INSTALL_PATH . 'config/mime.types';
```

If you are not using Apache, check the information available in `/etc/webapps/roundcubemail/config/defaults.inc.php`.

### PHP

Make sure to adjust following variables to these minimal values in your PHP configuration:

`/etc/php/php.ini`
```
date.timezone = "UTC"
```

and uncomment

```
extension=iconv
```

**If** you have configured `open_basedir` in `php.ini`, make sure it includes `/etc/webapps` and `/usr/share/webapps`, so PHP can open the required Roundcube files. If `open_basedir` is disabled/commented out (the default setting), you do not have to do anything.

### Webserver (Apache)

Copy the configuration file for Apache to its configuration directory:

```
# cp /etc/webapps/roundcubemail/apache.conf /etc/httpd/conf/extra/roundcube.conf
```

And include it at the bottom of

`/etc/httpd/conf/httpd.conf`
```
Include conf/extra/roundcube.conf
```

Restart Apache (`httpd.service`).

> **Note:** If using [php-fpm](Apache_HTTP_Server.md#using-php-fpm-and-mod_proxy_fcgi) remove the `php_admin_value open_basedir` line, otherwise you will not be able to access the page.

### Webserver (Nginx)

> **Note:** This assumes you already have a working [nginx](Nginx.md) server setup with [php-fpm](Nginx.md#fastcgi) and that php-fpm has been configured with a socket at `/var/run/php-fpm/php-fpm.sock`

#### Minimal example

This example is a bare minimum config for Roundcube to be served by nginx. For a more secure web server config setting up TLS/HTTPS with a program such as [Certbot](Certbot.md) is good practice.

> **Note:** Roundcube does not provide an official nginx configuration file. However, they do provide an example file [here](https://github.com/roundcube/roundcubemail/wiki/Installation#http-server)

> **Warning:** Make sure **NOT** to leave `$config['enable_installer'] = true;` in your configuration file as this may expose sensitive data from your server.
>
> Furthermore to secure the service setting up TLS/HTTPS with a program such as [Certbot](Certbot.md) is good practice. This example only uses basic HTTP (unencrypted) to act as something to be expanded upon.

Here we create a server block:

`/etc/nginx/nginx.conf`
```
server {
    // Roundcube will be served at http://mail.example.com/
    server_name mail.example.com;

    root /usr/share/webapps/roundcubemail/public_html;    
    index index.php;

    listen 80;

    gzip on;
    gzip_types text/plain text/css text/javascript text/less image/svg+xml image/x-icon;

    location ~ \.php$ {
        include fastcgi_params;
        fastcgi_index index.php;
        fastcgi_param SCRIPT_FILENAME $document_root$fastcgi_script_name;
        fastcgi_pass unix:/var/run/php-fpm/php-fpm.sock;
    }

    location /static.php {
        include fastcgi_params;
        fastcgi_split_path_info ^(.+\.php)(/.+)$;
        fastcgi_param SCRIPT_FILENAME $document_root$fastcgi_script_name;
        fastcgi_param PATH_INFO $fastcgi_path_info;
        fastcgi_pass unix:/var/run/php-fpm/php-fpm.sock;
    }
}
```

Documentation for the various directives within nginx such as the [location](https://nginx.org/en/docs/http/ngx_http_core_module.html#location) directive can be found in the nginx [official documentation](https://nginx.org/en/docs/).

#### Advanced example

> **Warning:** This is an example configuration of RoundCube running in an subdirectory of the web root (`/webmail` in this example) and has been compiled based on experiments with information from multiple sources. This information may also be quite outdated so proceed with caution, your mileage may vary.

Add a location block for RoundCube

`/etc/nginx/nginx.conf`
```
location /webmail {
    alias /usr/share/webapps/roundcubemail/public_html;

    location /webmail {
        try_files $uri $uri/ @webmail;
        
        location ~ \.php$ {
            include fastcgi_params;
            fastcgi_index index.php;
            fastcgi_param SCRIPT_FILENAME $request_filename;
            fastcgi_pass unix:/var/run/php-fpm/php-fpm.sock;
        }
    }

    location /webmail/static.php {
        include fastcgi_params;
        fastcgi_split_path_info ^(.+\.php)(/.+)$;
        fastcgi_param PATH_INFO $fastcgi_path_info;
        fastcgi_param SCRIPT_FILENAME $request_filename;
        fastcgi_pass unix:/var/run/php-fpm/php-fpm.sock;
    }
}

location @webmail {
    rewrite /webmail/$ /webmail/index.php last;
}
```

Finally [restart](Help/Reading.md#control-of-systemd-units) the `nginx.service` unit.

> **Note:** If you use the password plugin, add also `/dev/null` to the `open_basedir` list.

## Install Roundcube

Finally you can visit the Roundcube installation wizard in your browser: <http://localhost/roundcube/installer> or <http://localhost/webmail/installer/> if the alternate nginx config was used.

> **Warning:** For security reasons, you should **disable the installer when you have completed the wizard**: remove `$config['enable_installer'] = true;` from `config.inc.php`.

Because the `~/roundcube/config` directory contains sensitive information about your server, it is also a good idea to disallow access to this directory by adding these lines, too.

`/etc/httpd/conf/extra/roundcube.conf`
```
  <Directory /usr/share/webapps/roundcubemail/config>
     Options -FollowSymLinks
     AllowOverride None
     Require all denied
  </Directory>
```

## Tips and tricks

### Setting Roundcube up for use with an IMAP/SMTP server that only allows TLS authentication

It is quite common for modern IMAP/SMTP servers to only allow secured (encrypted) connection, say using STARTTLS. **If you are setting Roundcube up for TLS connection, the web-based installer will not help you.** You will need to edit the `/etc/webapps/roundcubemail/config/config.inc.php` by hand, adding the following lines:

```
 $config['imap_host'] = 'tls://mail.my_domain.org';
 // For STARTTLS IMAP
 $config['imap_conn_options'] = [
     'ssl' => [
       'cafile'  => '/etc/ssl/certs/Your_CA_certificate.pem',
       // For Letsencrypt use the following line if ISRG_Root_X1 is indeed the corresponding root certificate:
       //'cafile' => '/etc/ssl/certs/ISRG_Root_X1.pem',
       // Needed for example if you're using `localhost` as imap_host but your imap server presents another host name:
       //'peer_name'         => 'mail.my_domain.org',
     ],
 ];
 // For STARTTLS SMTP
 $config['smtp_conn_options'] = [
     'ssl' => [
       'cafile'  => '/etc/ssl/certs/Your_CA_certificate.pem',
       // For Letsencrypt use the following line if ISRG_Root_X1 is indeed the corresponding root certificate:
       //'cafile' => '/etc/ssl/certs/ISRG_Root_X1.pem',
       // Needed for example if you're using `localhost` as imap_host but your imap server presents another host name:
       //'peer_name'         => 'mail.my_domain.org',
     ],
 ];
```

where `mail.my_domain.org` is the `CN` host name in your SSL certificate (i.e. the hostname of your IMAP server), and `/etc/ssl/certs/Your_CA_certificate.pem` is the path to your SSL certificate.

A complete list of PHP SSL configuration options [can be found here](https://php.net/manual/en/context.ssl.php). For example you might need to adjust the `ciphers` element to correspond to the ciphers allowed by your IMAP server.

#### Update the roundcube database

```
# mysql -u root -p roundcubemail < /usr/share/webapps/roundcubemail/plugins/calendar/drivers/database/SQL/mysql.initial.sql
```

#### Configure the calendar service

The default configuration should suffice for most applications, however we still need to move it into place.

```
# cp /usr/share/webapps/roundcubemail/plugins/calendar/config.inc.php.dist /usr/share/webapps/roundcubemail/plugins/calendar/config.inc.php
```

#### Sabre\VObject\Property\Text Not Found

If you get this error, it means that either Sabre was not included with the plugin or it is out of date

```
# cd /usr/share/webapps/roundcubemail ; composer update ; composer require sabre/dav ~3.1.3
```

#### Enable the Plugin

`/etc/webapps/roundcubemail/config/config.inc.php`
```
$config['plugins'] = [
    'calendar'
];
```

### Synchronize address book with CardDav contacts

It is useful to use the Roundcube address book to have auto-completion features for address fields etc. If you have your contacts stored somewhere else and the remote application offers a CardDav server for synchronization, then you can use the [roundcubemail-plugin-carddav](https://aur.archlinux.org/packages/roundcubemail-plugin-carddav/) (AUR) extension to access your remote address book in Roundcube. To enable it, adjust following lines in your configuration file:

`/etc/webapps/roundcubemail/config/config.inc.php`
```
$config['plugins'] = [
    'carddav'
];
```

Further usage instructions can be found [here](https://github.com/blind-coder/rcmcarddav).

### Using Mark as Junk plugin to train SpamAssassin

The `markasjunk` plugin adds "mark as spam" or "mark as not spam" button to the message menu. This following setup uses such facility to easily train the [SpamAssassin](SpamAssassin.md) filter with `sa-learn`

Create a copy of `/usr/share/webapps/roundcubemail/plugins/markasjunk/config.inc.php.dist` as `config.inc.php` in the same directory and modify it to your needs. Now, make sure to have the following:

`/usr/share/webapps/roundcubemail/plugins/markasjunk/config.inc.php`
```
$config['markasjunk_learning_driver'] = 'cmd_learn';
$config['markasjunk_spam_cmd'] = '/usr/bin/vendor_perl/sa-learn --spam --username=%u %f';
$config['markasjunk_ham_cmd'] = '/usr/bin/vendor_perl/sa-learn --ham --username=%u %f';
```

Enable the plugin:

`/etc/webapps/roundcubemail/config/config.inc.php`
```
$config['plugins'] = [
    'markasjunk'
];
```

### Updating the database after an upgrade

After an upgrade, the database can be upgraded by running the script

```
# /usr/share/webapps/roundcubemail/bin/updatedb.sh --package=roundcube --dir=/usr/share/webapps/roundcubemail/SQL
```

## Troubleshooting

### SMTP Error: Authentication failure

You may first try to disable(comment) the following settings in *config.inc.php* as shown:

```
//$config['smtp_user'] = '%u';
//$config['smtp_pass'] = '%p';
```

### Recipient address rejected

You may get one of these errors, depending if you use TLS or STARTTLS:

```
 530 5.7.0 Must issue a STARTTLS command first
 554 5.7.1 <>: Recipient address rejected: Access denied
```

If that happens try adding the following lines to *config.inc.php*:

```
$config['smtp_user'] = '%u';
$config['smtp_pass'] = '%p';
```

## See also

- [Roundcube Wiki: Configuration Howto](https://github.com/roundcube/roundcubemail/wiki/Configuration)
- [Official web page](https://roundcube.net)
- [Official installation manual](https://github.com/roundcube/roundcubemail/wiki/Installation)
