---
title: "Caddy"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Caddy"
license: "GFDL-1.3-or-later"
categories: ["Web server"]
revision: 889116
updated: "2026-10-29"
---

# Caddy

[Caddy](https://caddyserver.com/) is a HTTP/3 capable [web server](List_of_applications/Internet/web-servers.md) with automatic HTTPS.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [caddy](https://archlinux.org/packages/?name=caddy) package.

## Plugins

If you need more than the base version of Caddy, you can use [xcaddy-bin](https://aur.archlinux.org/packages/xcaddy-bin/) (AUR) to customize your Caddy server build. This is useful if you need the additional plugins for DNS challenge, etc. Alternatively, if a pre-built package, with the plugins you require, is already available you may choose to install those from [AUR](https://aur.archlinux.org/packages/?O=0&K=caddy), for example [caddy-cloudflare](https://aur.archlinux.org/packages/caddy-cloudflare/) (AUR).

For a custom Caddy server build you can use *xcaddy* to build it with the necessary plugin modules:

```
$ xcaddy build [<caddy_version>]
   [--output <file>]
   [--with <module[@version][=replacement]>...]
```

For more information, see the [xcaddy repository](https://github.com/caddyserver/xcaddy).

Another option is [caddy-custom](https://aur.archlinux.org/packages/caddy-custom/) (AUR), which allows building Caddy with a custom plugin list.

## Configuration

Caddy 2 supports various configuration formats, see [config adapters](https://caddyserver.com/docs/config-adapters) (caddyfile, [nginx](Nginx.md), json, yaml, toml, among others).

Most commonly, Caddy is configured using a plain text file called [Caddyfile](https://caddyserver.com/docs/caddyfile). The `Caddyfile` starts with (an optional [global options block](https://caddyserver.com/docs/caddyfile/options) and) an address of the site to be served, and is followed by a number of directives.

A simple `Caddyfile` hosting the site at `localhost:2020`:

```
{
  http_port 2020
}

localhost:2020
file_server
```

## Usage

```
$ caddy help
$ caddy help run
```

Caddy can be run by any user from the page's directory, and the `Caddyfile` should be in the same directory:

```
$ caddy run
```

Alternatively you may specify a custom `Caddyfile`:

```
$ caddy run --config ../path/to/Caddyfile
```

### Systemd usage

[Start/enable](Help/Reading.md#control-of-systemd-units) `caddy.service`. This uses the config located in `/etc/caddy/Caddyfile`. After making changes to the config, [reload](Help/Reading.md#control-of-systemd-units)/[restart](Help/Reading.md#control-of-systemd-units) to apply the changes.

## Troubleshooting

### Certificate error

If you are facing any issues related to SSL certificates (especially on non-public domains), it is probably because the running caddy instance does not have permission to add the certificate to the system's trust store. This seems to be the case when `caddy.service` is used to autostart caddy.

To fix this, run the following as root. You only have to run this once in a very long time (lifetime of the root certificate).

```
# XDG_DATA_HOME=/var/lib caddy trust
```

If you are using admin API through socket use this instead :

```
# XDG_DATA_HOME=/var/lib caddy trust --address unix//run/caddy/admin.socket
```

## See also

- [Caddy Official Website](https://caddyserver.com/)
- [Caddy User Guide](https://caddyserver.com/docs)
- [Caddyfile documentation](https://caddyserver.com/docs/caddyfile)
