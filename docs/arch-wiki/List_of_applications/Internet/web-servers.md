---
title: "List of applications/Internet: Web servers"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/List_of_applications/Internet#Web_servers"
license: "GFDL-1.3-or-later"
categories: ["Internet applications", "Lists of software"]
revision: 889143
updated: "2026-10-30"
part_of: "List_of_applications/Internet.md"
---

# List of applications/Internet: Web servers

A [web server](https://en.wikipedia.org/wiki/Web_server) serves HTML web pages and other files via HTTP to clients like [web browsers](../../Category/Web_browser.md). The major web servers can be interfaced with programs to serve dynamic content ([web applications](../../Category/Web_applications.md)).

See also: [Category:Web server](../../Category/Web_server.md), [Wikipedia:Comparison of web server software](https://en.wikipedia.org/wiki/Comparison_of_web_server_software)

- **[Apache HTTP Server](../../Apache_HTTP_Server.md)** — A high performance Unix-based HTTP server.
  <https://httpd.apache.org/> || [apache](https://archlinux.org/packages/?name=apache)

- **[Caddy](../../Caddy.md)** — HTTP/3 web server with automatic HTTPS.
  <https://caddyserver.com/> || [caddy](https://archlinux.org/packages/?name=caddy)

- **[Hiawatha](../../Hiawatha.md)** — Secure and advanced web server.
  <https://hiawatha.leisink.net/> || [hiawatha](https://aur.archlinux.org/packages/hiawatha/) (AUR)

- **[Lighttpd](../../Lighttpd.md)** — A secure, fast, compliant and very flexible web-server.
  <https://www.lighttpd.net/> || [lighttpd](https://archlinux.org/packages/?name=lighttpd)

- **[nginx](../../Nginx.md)** — Lightweight HTTP server and IMAP/POP3 proxy server.
  <https://nginx.org/> || [nginx](https://archlinux.org/packages/?name=nginx)

- **sthttpd** — Supported fork of the thttpd web server.
  <https://github.com/blueness/sthttpd> || [sthttpd](https://aur.archlinux.org/packages/sthttpd/) (AUR)

- **Traefik** — A modern reverse proxy and load balancer that makes deploying microservices easy.
  <https://traefik.io/traefik/> || [traefik](https://archlinux.org/packages/?name=traefik)

- **yaws** — Web server/framework written in Erlang.
  <https://erlyaws.github.io/> || [yaws](https://aur.archlinux.org/packages/yaws/) (AUR)

## Static web servers

- **Apache Traffic Server** — Fast, scalable and extensible HTTP/1.1 and HTTP/2 compliant caching proxy server.
  <https://trafficserver.apache.org/> || [trafficserver](https://aur.archlinux.org/packages/trafficserver/) (AUR)

- **darkhttpd** — A small and secure static web server, written in C, does not support HTTPS or Auth.
  <https://unix4lyfe.org/darkhttpd/> || [darkhttpd](https://archlinux.org/packages/?name=darkhttpd)

- **http.server** — [Python](../../Python.md) standard library module, which can be used from the command-line, but due to security considerations not recommended for production.
  <https://docs.python.org/library/http.server.html> || [python](https://archlinux.org/packages/?name=python)

- **[miniserve](../../Miniserve.md)** — Rust alternative to darkhttpd with UTF-8, optional HTTP authentication, file uploading, and more.
  <https://github.com/svenstaro/miniserve> || [miniserve](https://archlinux.org/packages/?name=miniserve)

- **quark** — An extremely small and simple http get-only web server. It only serves static pages on a single host.
  <https://tools.suckless.org/quark/> || [quark-git](https://aur.archlinux.org/packages/quark-git/) (AUR)

- **serve** — Static file serving and directory listing.
  <https://github.com/zeit/serve> || [nodejs-serve](https://aur.archlinux.org/packages/nodejs-serve/) (AUR)

## Specialized web servers

- **chezdav** — WebDAV server that allows to share a particular directory.
  <https://wiki.gnome.org/phodav> || [phodav](https://archlinux.org/packages/?name=phodav)

- **LibreKitten** — Block-based programming language based off Scratch that includes a web server extension.
  <https://librekitten.org> || [librekitten-cli-bin](https://aur.archlinux.org/packages/librekitten-cli-bin/) (AUR)

- **Mongoose** — Embedded web server library, supports WebSocket and MQTT.
  <https://github.com/cesanta/mongoose> || [mongoose](https://aur.archlinux.org/packages/mongoose/) (AUR)

- **OnionShare** — Lets you securely and anonymously send and receive files. It works by starting a web server, making it accessible as a Tor onion service, and generating an unguessable web address so others can download files from you, or upload files to you.
  <https://onionshare.org/> || [onionshare](https://archlinux.org/packages/?name=onionshare)

- **Transfer More** — A minimalist open-source upload HTTP server to store and share files temporarily, written in Crystal, and based on Kemal.
  <https://up.sceptique.eu/> || [transfer-more](https://aur.archlinux.org/packages/transfer-more/) (AUR)

- **VServer** — GTK application, which opens an http server in the selected folder and shares your files.
  <https://github.com/bcedu/ValaSimpleHTTPServer> || [vserver-git](https://aur.archlinux.org/packages/vserver-git/) (AUR)

- **webhook** — Small server for creating HTTP endpoints (hooks)
  <https://github.com/adnanh/webhook> || [webhook](https://archlinux.org/packages/?name=webhook)

- **Woof** — An ad-hoc single file webserver; Web Offer One File.
  <https://www.home.unix-ag.org/simon/woof.html> || [woof](https://aur.archlinux.org/packages/woof/) (AUR)

## WSGI servers

- **Gunicorn** — A Python WSGI HTTP Server for UNIX.
  <https://gunicorn.org/> || [gunicorn](https://archlinux.org/packages/?name=gunicorn)

- **[uWSGI](../../UWSGI.md)** — A fast, self-healing and developer/sysadmin-friendly application container server written in C.
  <https://uwsgi-docs.readthedocs.io/> || [uwsgi](https://archlinux.org/packages/?name=uwsgi)

- **Waitress** — A WSGI server for Python 3.
  <https://github.com/Pylons/waitress> || [python-waitress](https://archlinux.org/packages/?name=python-waitress)

Apache also supports WSGI with [mod_wsgi](../../Apache_HTTP_Server/mod_wsgi.md).

## Performance testing

- **httperf** — Can generate various HTTP workloads, written in C.
  <https://github.com/httperf/httperf> || [httperf-git](https://aur.archlinux.org/packages/httperf-git/) (AUR)

- **httping** — A "ping"-like tool for HTTP requests
  <https://www.vanheusden.com/httping/> || [httping](https://archlinux.org/packages/?name=httping)

- **http_load** — A webserver performance testing tool, runs in a single process.
  <https://www.acme.com/software/http_load/> || [http_load](https://aur.archlinux.org/packages/http_load/) (AUR)

- **siege** — An HTTP regression testing and benchmarking utility.
  <https://www.joedog.org/siege-home/> || [siege](https://archlinux.org/packages/?name=siege)

- **vegeta** — HTTP load testing tool, written in Go.
  <https://github.com/tsenart/vegeta> || [vegeta](https://archlinux.org/packages/?name=vegeta)

- **Web Bench** — Benchmarking tool, uses fork() for simulating multiple clients.
  <http://home.tiscali.cz/~cz210552/webbench.html> || [webbench](https://aur.archlinux.org/packages/webbench/) (AUR)
