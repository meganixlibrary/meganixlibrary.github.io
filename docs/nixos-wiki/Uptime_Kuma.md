---
title: "Uptime Kuma"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Uptime_Kuma"
license: "MIT"
updated: "2025-04-09"
revision: 21144
categories: ["Server", "Web Applications"]
---

# Uptime Kuma

[Uptime Kuma](https://uptime.kuma.pet/) is a self-hosted, open-source monitoring tool that allows you to track the uptime of your websites and services. It offers a user-friendly interface, supports various notification services, and enables the creation of customizable status pages.

## Setup

To enable Uptime Kuma on your NixOS instance, add following to your system config and apply

```nixos
services.uptime-kuma.enable = true;
```

Go to <http://localhost:3001> to setup a user account and to configure the app.

## See also

- [Nagios](Nagios.md), monitoring daemon and web interface
- [Prometheus](Prometheus.md), event monitoring and alerting
