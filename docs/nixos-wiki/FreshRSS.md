---
title: "FreshRSS"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/FreshRSS"
license: "MIT"
updated: "2026-07-14"
revision: 33593
categories: ["Server"]
---

# FreshRSS

**[FreshRSS](https://freshrss.org)** is a self-hosted RSS and Atom feed aggregator. It is lightweight, multi-user, and supports custom tags, an API for mobile clients (Google Reader API and Fever API), WebSub push notifications, XPath-based web scraping (for generating feeds from websites that have no RSS/Atom feed published), OPML import/export, themes, and extensions.

## Installation

Enable the FreshRSS module in your configuration:

```
services.freshrss.enable = true;
```

This creates a PHP-FPM pool and an nginx virtual host automatically.

## Configuration

### Basic setup

```
services.freshrss = {
    enable = true;
    virtualHost = "freshrss.example.com";
    baseUrl = "https://freshrss.example.com";
    webserver = "nginx";
    defaultUser = "desired-user-name";
    passwordFile = "/etc/secrets/freshrss";
  };
```

Unlike some NixOS service modules, FreshRSS does not automatically create the database, so you must set it up yourself, e.g. using PostgreSQL:

```
services.postgresql = {
    enable = true;
    ensureDatabases = [ "freshrss" ];
    ensureUsers = [
      {
        name = "freshrss";
        ensureDBOwnership = true;
      }
    ];
  };
```

The module sets up the `root` and `locations` for the virtual host automatically. You are responsible for adding TLS settings (`forceSSL`, `enableACME` or `useACMEHost`) to the virtual host.

```
services.nginx.virtualHosts."freshrss.example.com" = {
    forceSSL = true;
    enableACME = true;
  };
```

If you run into issues with cert-issuing, manually triggering a renew might help:[^1]

```
systemctl start acme-order-renew-freshrss.example.com.service
```

### Password file

The `passwordFile` must contain the plaintext password and be readable by the `freshrss` user:

`/etc/secrets/freshrss`
```text
your-password
```

Create the file with correct permissions:

```
$ sudo echo "your-password" | sudo tee /etc/secrets/freshrss
$ sudo chown freshrss:freshrss /etc/secrets/freshrss
$ sudo chmod 400 /etc/secrets/freshrss
```

> **Note:** This password is only used for initial user creation. After first login, you should change it through the FreshRSS web interface. If you wish to stick with a password file, [agenix](https://github.com/ryantm/agenix) or [sops](https://github.com/mic92/sops-nix) should be used instead.

### Caddy

The module supports Caddy as an alternative to nginx via the [`services.freshrss.webserver`](https://search.nixos.org/options?show=services.freshrss.webserver) option:

```
services.freshrss = {
    webserver = "caddy";
  };
```

Caddy handles TLS automatically. Further customization can be done via [`services.caddy.virtualHosts`](https://search.nixos.org/options?show=services.caddy.virtualHosts).

### Mobile API

To enable the Google Reader and Fever APIs for mobile clients:

```
services.freshrss.api.enable = true;
```

Users must then set individual API passwords in their profile settings.

## See also

- [Tt-rss](Tt-rss.md) — an alternative self-hosted RSS reader with a NixOS module
- [RSSHub](RSSHub.md) — an RSS feed generator for sites that do not natively provide feeds

## References

- [FreshRSS official website](https://freshrss.org/)
- [FreshRSS on GitHub](https://github.com/FreshRSS/FreshRSS)

[^1]: <https://discourse.nixos.org/t/security-acme-defaults-to-minica-instead-of-lego-with-cloudflare-dns-on-nixos-25-11/73220>
