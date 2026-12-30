---
title: "Pufferpanel"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Pufferpanel"
license: "GFDL-1.3-or-later"
categories: ["Servers", "Web admin interfaces"]
revision: 815810
updated: "2024-09-03"
---

# Pufferpanel

**Related articles**

- [Minecraft](Minecraft.md)

From [Pufferpanel](https://www.pufferpanel.com/):

PufferPanel is an open source game server management panel designed to be easy to use and easy to install. PufferPanel supports Minecraft, Spigot, Sponge, Source Dedicated Servers, BungeeCord, PocketMine, Forge, and much more.

> **Note:** Although the panel itself is open source, Minecraft server software are EULA licensed, open source modifications such as Forge or Spigot still rely on the EULA licensed binary distributed by Mojang.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [pufferpanel-bin](https://aur.archlinux.org/packages/pufferpanel-bin/) (AUR) package.

In order to be able to login to the web interface, and configure the installation you will need to create a user:

```
# pufferpanel user add
```

This will bring up a command line interactive prompt.

> **Note:** Ensure to enter `Y` to the admin question, otherwise the user will not be able to configure the instance within [#Configuration](Pufferpanel.md#configuration)

After creating the admin user, you can [Start/enable](Help/Reading.md#control-of-systemd-units) `pufferpanel.service`.

## Configuration

*Pufferpanel* configuration can be found under `/etc/pufferpanel`. Within this directory you will find a `config.json` file which contains all the configuration for the instance. Email templates can be found within `/etc/pufferpanel/email`, this allows for the configuration of the notification emails sent to users.

You can configure the panel through the web interface, by logging in as the administrator account which you created during [#Installation](Pufferpanel.md#installation) and going to the `Settings`.

### Reverse proxy

By default, *pufferpanel* does not support TLS encryption, it relies on other web servers to reverse proxy to provide TLS support.

> **Note:**
> - Upstream strongly recommends you to use TLS encryption (https) to prevent accounts credentials being leaked, pufferpanel should never be open to the internet unless reverse proxied.
> - Regardless of the chosen HTTP server, ensure to [Start/enable](Help/Reading.md#control-of-systemd-units) the service, otherwise *pufferpanel* will not be accessible over HTTPS.

#### Nginx

Ensure you have [installed nginx](Nginx.md#installation), then follow the upstream guide [\[1\]](https://docs.pufferpanel.com/en/latest/guides/nginx.html).

#### Apache

Ensure you have [installed Apache](Apache_HTTP_Server.md#installation), then follow the upstream guide [\[2\]](https://docs.pufferpanel.com/en/latest/guides/apache.html).

#### Caddy

Ensure you have [installed Caddy](Caddy.md#installation), then follow the upstream guide [\[3\]](https://docs.pufferpanel.com/en/latest/guides/caddy.html).

### Database

By default, *pufferpanel* uses a [sqlite3](SQLite.md) database, located at `/var/lib/pufferpanel/database.db`.

Other, external databases, are also supported for scalability and redundancy, along with the ability to change the path of the embedded *sqlite3* database.

#### MySQL/MariaDB

Ensure you have [installed MariaDB](MariaDB.md#installation) and [configured MariaDB](MariaDB.md#configuration), then follow the configuration provided by upstream [\[4\]](https://docs.pufferpanel.com/en/latest/guides/database.html#mysql-mariadb).

#### PostgreSQL

Ensure you have [installed PostgreSQL](PostgreSQL.md#installation), followed [initial configuration](PostgreSQL.md#initial-configuration) and [created a user and database](PostgreSQL.md#create-your-first-databaseuser), then follow the configuration provided by upstream [\[5\]](https://docs.pufferpanel.com/en/latest/guides/database.html#postgressql).

#### Microsoft SQL Server

Follow the configuration provided by upstream [\[6\]](https://docs.pufferpanel.com/en/latest/guides/database.html#microsoft-sql-server).

> **Note:**
> - Microsoft SQL Server is proprietary unlike the other alternative databases provided above.
> - Not supported by Arch Linux officially, must be installed using [mssql-server](https://aur.archlinux.org/packages/mssql-server/) (AUR) AUR package.
> - There is no ArchWiki page for the configuration of Microsoft SQL Server, thus you must follow the [Microsoft Documentation](https://learn.microsoft.com/en-us/sql/linux/sql-server-linux-configure-mssql-conf).

## See also

- [Official documentation](https://docs.pufferpanel.com/en/latest/)
