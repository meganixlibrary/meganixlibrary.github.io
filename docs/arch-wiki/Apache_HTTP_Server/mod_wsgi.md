---
title: "Apache HTTP Server/mod_wsgi"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Apache_HTTP_Server/mod_wsgi"
license: "GFDL-1.3-or-later"
aliases: ["Mod wsgi"]
categories: ["Web server"]
revision: 884138
updated: "2026-08-31"
---

# Apache HTTP Server/mod_wsgi

According to the [project's site](https://github.com/GrahamDumpleton/mod_wsgi):

The aim of mod_wsgi is to implement a simple to use Apache module which can host any Python application which supports the Python WSGI interface. The module would be suitable for use in hosting high performance production web sites, as well as your average self managed personal sites running on web hosting services.

mod_wsgi is an [Apache HTTP Server](../Apache_HTTP_Server.md) module that embeds a [Python](https://www.python.org) application within the server and allow them to communicate through the Python WSGI interface as defined in the [Python PEP 333](https://www.python.org/dev/peps/pep-0333/). WSGI is one of the Python ways to produce high quality and high performance web applications.

WSGI provide a standard way to interface different web-apps without hassle. Several well-known python applications or frameworks provide wsgi for easy deployment and embedding. It means that you can embed your Django-powered blog and your project's Trac into a single Pylons application that wraps around them to deals with, say, authentication without modifying the formers.

Example:

- [Pylons](https://www.pylonsproject.org/)
- [Django](https://www.djangoproject.com/)
- [Turbo-gear](https://turbogears.org/)
- [Trac](https://trac.edgewall.org/)
- [Moin-moin](https://moinmo.in/)
- [Zope](https://www.zope.org/)

## Installation

[Install](../Help/Reading.md#installation-of-packages) [mod_wsgi](https://aur.archlinux.org/packages/mod_wsgi/) (AUR) which provides the module working with all common versions of Python (3.x).

## Apache configuration

As indicated during installation, add the following line to the configuration file of Apache:

`/etc/httpd/conf/httpd.conf`
```
LoadModule wsgi_module modules/mod_wsgi.so
```

[Restart](../Help/Reading.md#control-of-systemd-units) `httpd.service`.

Check that Apache is running properly. If the previous command returned nothing, it means that the launch of Apache went well. Otherwise, you can see errors with the `httpd.service` [unit status](../Help/Reading.md#control-of-systemd-units).

## Module test

Add this line in Apache configuration file:

`/etc/httpd/conf/httpd.conf`
```
WSGIScriptAlias /wsgi_app /srv/http/wsgi_app.py
```

Create a test file:

`/srv/http/wsgi_app.py`
```
#-*- coding: utf-8 -*-
def wsgi_app(environ, start_response):
    import sys
    output = sys.version.encode('utf8')
    status = '200 OK'
    headers = [('Content-type', 'text/plain'),
               ('Content-Length', str(len(output)))]
    start_response(status, headers)
    yield output

# mod_wsgi need the *application* variable to serve our small app
application = wsgi_app
```

[Restart](../Help/Reading.md#control-of-systemd-units) `httpd.service`

You can check the proper functioning by going to the following address : <http://localhost/wsgi_app>

## See also

- [LAMP](../Category/Web_applications.md)
- [Quick Configuration Guide](https://modwsgi.readthedocs.org/en/develop/user-guides/quick-configuration-guide.html)
