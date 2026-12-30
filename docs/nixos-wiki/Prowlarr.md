---
title: "Prowlarr"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Prowlarr"
license: "MIT"
updated: "2025-05-14"
revision: 21441
categories: ["Applications", "Server"]
---

# Prowlarr

[Prowlarr](https://prowlarr.com/) is an indexer manager/proxy built on the popular \*arr .net/reactjs base stack to integrate with your various PVR apps. Prowlarr supports management of both Torrent Trackers and Usenet Indexers. It integrates seamlessly with Lidarr, Mylar3, Radarr, Readarr, and Sonarr offering complete management of your indexers with no per app Indexer setup required

## Setup

Prowlarr is best installed as a service on NixOS in your configuration.nix.

A basic install can be done using the following options:

```nix
services.prowlarr = {
  enable = true;
  openFirewall = true;
};
```

The `openFirewall` option is used to open port `9696` on the host firewall.
