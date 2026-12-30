---
title: "PeerTube"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/PeerTube"
license: "MIT"
updated: "2026-10-28"
revision: 35268
categories: ["Web Applications", "Server"]
aliases: ["Peertube"]
---

# PeerTube

[PeerTube](https://joinpeertube.org) is a web application to host, browse and share uploaded videos via P2P in a federated network.

NixOS options to setup PeerTube as a service can be found here: [PeerTube Options](https://search.nixos.org/options?query=services.peertube&type=options)

## Installation

Following example code initializes a simple PeerTube instance

`/etc/nixos/configuration.nix`
```nix
networking.extraHosts = ''
  127.0.0.1 peertube.local
'';

services.peertube = {
  enable = true;
  localDomain = "peertube.local";
  enableWebHttps = false;
  secrets.secretsFile = "/run/secrets/peertube";
  database.createLocally = true;
  redis.createLocally = true;
  settings = {
    listen.hostname = "0.0.0.0";
    instance.name = "PeerTube Test Server";
  };
};
```

After rebuilding your system, open <http://peertube.local:9000> in your browser to access PeerTube. The default administrator username is `root`. The initial password will be logged into the system journal, see the output of `journalctl -u peertube | grep "root" -A 2`.

The generated config lives at: `/var/lib/peertube/config/production.json`.
