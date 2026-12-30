---
title: "Modoboa"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Modoboa"
license: "GFDL-1.3-or-later"
categories: ["Mail server"]
revision: 878064
updated: "2026-06-06"
---

# Modoboa

[Modoboa](https://modoboa.org/) is a mail hosting and management platform including a modern and simplified Web User Interface designed to work with [Postfix](Postfix.md) and [Dovecot](Dovecot.md).

For context, please see [List of applications/Internet#Mail servers](List_of_applications/Internet/communication.md#mail-servers)

When setting up this program seems like the aur repo is a basic way to install the dependencies but lacks a lot of the system setup that you currently have to do manually. Here is a few details on how to setup modoboa as a system service.

> **Note:** There are a few issues right now when installing Modoboa so this wiki article is currently unfinished and needs revision.

## Installation

> **Tip:** As of writing this article, the aur repo is out of date as of python3.12. There is a user maintained repo to install [modoboa](https://aur.archlinux.org/packages/modoboa/) (AUR) which installs the python module installed into `/usr/lib/python3.12/site-packages/modoboa` or whichever python version you are currently running. But it is missing a number of packages including [python-django-rq](https://aur.archlinux.org/packages/python-django-rq/) (AUR) [python-magic](https://archlinux.org/packages/?name=python-magic) [python-tldextract](https://archlinux.org/packages/?name=python-tldextract) [python-reportlab](https://archlinux.org/packages/?name=python-reportlab) [python-aiosmtplib](https://aur.archlinux.org/packages/python-aiosmtplib/) (AUR) and a version conflict with [python-lxml](https://archlinux.org/packages/?name=python-lxml). Until those are fixed please use the python installation through pip

To install modoboa through pip please create a [python-virtualenv](https://archlinux.org/packages/?name=python-virtualenv). You can also make a `modoboa` user if you want to encapsulate the program.

Find a place to put modoboa then run:

```
mkdir modoboa
cd /modoboa
virtualenv env
. env/bin/activate.fish
```

Then once you are in the virtual environment install modoboa:

> **Note:** These packages are needed before building modoboa: base-devel python libxml2 libxslt libjpeg-turbo rrdtool libffi openssl pkgconf cairo

```
pip install modoboa
```

If you feel inclined you can [read the documentation](https://modoboa.readthedocs.io/en/latest/index.html). Additionally here is a link to the github for reference: [Modoboa-Github](https://github.com/modoboa/modoboa).

Once installing [modoboa](https://aur.archlinux.org/packages/modoboa/) (AUR) you will have access to two command line utilities:

- `modoboa-cli`
- `modoboa-admin.py`

### Databases

Modoboa requires one of these databases:

- [PostgreSQL](PostgreSQL.md)
- [MariaDB](MariaDB.md) or [MySQL](MySQL.md)
- [SQLite](SQLite.md)

Please follow the installation process for whichever database you want to use and set it up before continuing.

#### Using PostgreSQL

If you use [PostgreSQL](PostgreSQL.md) you must install the python dependency [\[1\]](https://modoboa.readthedocs.io/en/latest/manual_installation/modoboa.html#database)

```
pip install psycopg[binary]>=3.1
```

Then create a user and datbase for modoboa to use:

```
sudo -l -u postgres createuser --no-createdb modoboa
sudo -l -u postgres createdb --owner=modoboa modoboa
```

#### Using MySQL or MariaDB

For [MySQL](MySQL.md) or [MariaDB](MariaDB.md) you must install the python dependency [\[2\]](https://modoboa.readthedocs.io/en/latest/manual_installation/modoboa.html#database)

```
pip install mysqlclient
```

Once installed create an associated user:

```
CREATE DATABASE modoboa;
CREATE USER 'modoboa'@'localhost' IDENTIFIED  BY 'my-strong-password-here';
GRANT ALL PRIVILEGES ON modoboa.* TO 'modoboa'@'localhost';
```

#### Using SQLite

No required dependencies besides installing [SQLite](SQLite.md).

## Making a Modoboa Instance

To start with Modoboa, until the aur repo is fixed follow the instructions above on installing a virtual environment and pip install modoboa. Then you can proceed to creating the [Django](Django.md) project.

### Building your Instance

Now deploy your modoboa. Once you have everything installed you can create an instance of the Django web-server using the command `modoboa-admin.py deploy instance ...`. This will create a [Django](Django.md) project in the directory `./instance` in your working directory.

By default without introducing any database arguments Modoboa, it will prompt you for which database you want to use through an interactive console. If you use the [SQLite](SQLite.md) method it will create a database in your working directory under the name `./instance`.

```
modoboa-admin.py deploy instance --collectstatic --domain <hostname of your server>
```

The interactive prompt will ask you which database you want and to start you can just use sqlite3 while you are setting up your system:

```
Configuring database connection: default
Database type (mysql, postgres or sqlite3): sqlite3
```

#### Specifying a Sqlite Location

Alternatively, you can specify the location of your [SQLite](SQLite.md) database.

```
modoboa-admin.py deploy instance --collectstatic --domain <hostname of your server> --dburl default:sqlite:////full/path/to/your/database/file.sqlite
```

#### Other Databases

If you are going to use an alternative database use this syntax `<mysql|postgres>://[user:pass@][host:port]/dbname` for the connection string. Here is a filled out example,

```
modoboa-admin.py deploy instance_name --collectstatic --domain example.com --dburl default:postgres://user:pass@[localhost]/modoboa
```

For more information on running the different databases see

```
modoboa-admin.py help deploy
```

[Or read the documentation](https://modoboa.readthedocs.io/en/latest/manual_installation/modoboa.html#database)

### Running the Django Instance

Before you can run modoboa you need to setup your webserver because it is dependent on your domain.

Once you have used `modoboa-admin.py` to create a `instance` directory, you can `cd` into the directory and there will be a `manage.py` file which would be familiar to anyone who uses [Django](Django.md).

To view the various services in the django project you can run in the `instance` directory:

```
python manage.py
```

### Setting up Nginx

In this example we will use Gunicorn to run a unix socket for the modoboa webserver. While in the virtual environment for modoboa, please install gunicorn to host the webserver. [You can also use uwsgi](https://modoboa.readthedocs.io/en/latest/manual_installation/webserver.html#nginx).

```
pip install gunicorn
```

Then we can setup a [Nginx](Nginx.md) config accordingly. Make your configuration file however you do it. I have a `/etc/nginx/available` directory that I place config files then system link them to `/etc/nginx/enables` which is included in the `/etc/nginx/nginx.conf`.

I placed the the following in `/etc/nginx/available/modoboa.conf`

```
upstream modoboa {
     server      unix:/var/run/gunicorn/modoboa.sock fail_timeout=0;
```

}

```
server {
     server_name domain.com;
     root <modoboa_instance_path>;

     access_log  /var/log/nginx/modoboa.access.log;
     error_log /var/log/nginx/modoboa.error.log;

     location /sitestatic/ {
             autoindex on;
     }

     location /media/ {
             autoindex on;
     }

     location / {
             proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
             proxy_set_header Host $http_host;
             proxy_redirect off;
             proxy_set_header X-Forwarded-Protocol ssl;
             proxy_pass http://modoboa;
     }
}
```

Now for ssl you need to install [certbot](https://archlinux.org/packages/?name=certbot) and the nginx plugin [certbot-nginx](https://archlinux.org/packages/?name=certbot-nginx). Then run

```
sudo certbot --nginx run
```

To enable tls.
