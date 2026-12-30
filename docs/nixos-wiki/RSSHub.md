---
title: "RSSHub"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/RSSHub"
license: "MIT"
updated: "2026-09-26"
revision: 34776
---

# RSSHub

[RSSHub](https://rsshub.app) is an open-source RSS feed generator that can produce RSS and Atom feeds from virtually any website or service, including platforms that do not natively support RSS.

## Setup

Enable the service by adding the following to your NixOS configuration:

```nix
services.rsshub.enable = true;
```

After rebuild, RSSHub will be available at `http://localhost:1200`

## See also

- [RSSHub documentation](https://docs.rsshub.app)
