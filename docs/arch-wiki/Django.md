---
title: "Django"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Django"
license: "GFDL-1.3-or-later"
categories: ["Web frameworks"]
revision: 857868
updated: "2025-12-20"
---

# Django

[Django](https://www.djangoproject.com) is a high-level [Python](Python.md) Web framework which follows the model–view–template (MVT) architectural pattern.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [python-django](https://archlinux.org/packages/?name=python-django) package. Documentation can be installed with the [python-django-docs](https://aur.archlinux.org/packages/python-django-docs/) (AUR) package.

### Database driver

There are different database backends available for Django:

- For a [PostgreSQL](PostgreSQL.md) backend install the [python-psycopg2](https://archlinux.org/packages/?name=python-psycopg2) package.
- If you intend to use a [MySQL](MySQL.md) database as backend, install the [python-mysqlclient](https://archlinux.org/packages/?name=python-mysqlclient) package.

## Usage

If you wish to start a Django project, use `django-admin` command

```
$ django-admin startproject mysite
```

This will create a `mysite` directory in your current directory. It will also create a `manage.py` script, which will let you interact with your project.

More information you will find in the [official Django tutorial](https://docs.djangoproject.com/en/4.0/intro/tutorial01/) and [Django documentation](https://docs.djangoproject.com/en/).

## See also

- [awesome-django](https://github.com/wsvincent/awesome-django) - A curated list of Django apps, projects and resources.
- [Django vs Flask](https://devel.tech/features/django-vs-flask/) - Comparison of Django and Flask frameworks.
