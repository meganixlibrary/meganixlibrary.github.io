---
title: "Miniflux"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Miniflux"
license: "MIT"
updated: "2026-11-15"
revision: 35447
categories: ["Web Applications", "Server"]
---

# Miniflux

[Miniflux](https://miniflux.app) is a minimalist and opinionated feed reader webapp written in Go.

## Setup

Following example configuration will setup Miniflux on your server, running it on <http://localhost:8080> with login credentials for user `admin` and password `password`.

```nix
environment.etc."miniflux-secret".text = ''
ADMIN_USERNAME=admin
ADMIN_PASSWORD=password
'';

services.miniflux = {
  enable = true;
  adminCredentialsFile = "/etc/miniflux-secret";
};
```

## See also

- [Tiny Tiny RSS](Tt-rss.md), a free and open source web-based news feed (RSS/Atom) reader and aggregator.
- [FreshRSS](FreshRSS.md), self-hosted RSS and Atom feed aggregator. Leighweight and multi-user support.
