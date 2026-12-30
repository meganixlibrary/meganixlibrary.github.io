---
title: "Homer"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Homer"
license: "MIT"
updated: "2025-12-29"
revision: 29272
categories: ["Server", "Web Applications"]
---

# Homer

[Homer](https://github.com/bastienwirtz/homer) is a web server with a full static html/js dashboard, based on a simple yaml configuration file.

## Installation

To install Homer on your device, add the following section to your NixOs configuration file:

`/etc/nixos/configuration.nix`
```nix
service.homer.enable = true;
```
