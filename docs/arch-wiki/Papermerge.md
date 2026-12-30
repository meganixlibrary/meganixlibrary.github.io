---
title: "Papermerge"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Papermerge"
license: "GFDL-1.3-or-later"
categories: ["Servers"]
revision: 834073
updated: "2025-05-17"
---

# Papermerge

[Papermerge](https://papermerge.com/) is an open source document management system for digital archives.

## Installation

Install the [papermerge-core](https://aur.archlinux.org/packages/papermerge-core/) (AUR) package. Installation and updates of the package automatically run the database migrations.

## Start

[Start/enable](Help/Reading.md#control-of-systemd-units) `papermerge-gunicorn.service` and `papermerge-worker.service` Your papermerge instance should now be available at port 9001.

## Configuration

For details on papermerge configuration, visit its official [documentation](https://docs.papermerge.io). The main configuration file is located at `/etc/papermerge.conf.py`.

> **Note:** The [papermerge-core](https://aur.archlinux.org/packages/papermerge-core/) (AUR) package creates a `papermerge` system user and provides a `papermerge-manage` command which should always be run as the `papermerge` user. See [below](Papermerge.md#create-admin-user) for an example. The `papermerge-manage` command should be used wherever the official documentation refers to `manage.py`.

Do not forget to [restart](Help/Reading.md#control-of-systemd-units) `papermerge-gunicorn.service` and `papermerge-worker.service` after changing configurations.

### Create admin user

After initial installation, you should create an admin user for your papermerge instance using the papermerge UNIX user:

```
[papermerge]$ papermerge-manage createsuperuser
```

### Nginx

Install [Nginx](Nginx.md) and use the following configuration as a starting point for the papermerge virtual host:

`/etc/nginx/sites-available/papermerge.domain.tld`
```
server {
    server_name papermerge.domain.tld;
    listen 80;
    listen [::]:80;

    location /static/ {
        alias /var/lib/papermerge/static/;
    }

    location /media/ {
        alias /var/lib/papermerge/media/;
    }

    location / {
        proxy_pass http://127.0.0.1:9001;
    }
}
```

### Redis

It is [recommended](https://github.com/ciur/papermerge/issues/198#issuecomment-717712591) to use [Redis](Valkey.md) as a message broker instead of the default filesystem-based approach.

Install [redis](https://aur.archlinux.org/packages/redis/) (AUR) and [python-redis](https://archlinux.org/packages/?name=python-redis) and [start/enable](Help/Reading.md#control-of-systemd-units) `redis.service`. In `/usr/lib/python3.9/site-packages/config/settings/base.py` replace

`/usr/lib/python3.9/site-packages/config/settings/base.py`
```
CELERY_BROKER_URL = "filesystem://"
CELERY_BROKER_TRANSPORT_OPTIONS = {
    'data_folder_in': PAPERMERGE_TASK_QUEUE_DIR,
    'data_folder_out': PAPERMERGE_TASK_QUEUE_DIR,
}
```

with

`/usr/lib/python3.9/site-packages/config/settings/base.py`
```
CELERY_BROKER_URL = "redis://"
CELERY_BROKER_TRANSPORT_OPTIONS = {}
CELERY_RESULT_BACKEND = "redis://localhost/0"
```

and [restart](Help/Reading.md#control-of-systemd-units) `papermerge-gunicorn.service` and `papermerge-worker.service`
