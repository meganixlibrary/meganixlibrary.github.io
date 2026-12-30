---
title: "ONLYOFFICE DocumentServer"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/ONLYOFFICE_DocumentServer"
license: "MIT"
updated: "2026-04-05"
revision: 30998
categories: ["Server", "Web Applications"]
aliases: ["ONLYOFFICE Docs", "ONLYOFFICE Document Server", "Onlyoffice-Documentserver"]
---

# ONLYOFFICE DocumentServer

[ONLYOFFICE DocumentServer](https://www.onlyoffice.com/) is a full-featured backend for editing different office documents like Open Document, Word, Excel, etc. online in your browser. The software is open source and can be easily deployed and integrated into existing server software. Available frontends are [Nextcloud](Nextcloud.md) or the ONLYOFFICE CommunityServer. It can also be used in own software, see [following examples](https://github.com/ONLYOFFICE/document-server-integration) for PHP, Node.js, etc.

## Installation

A minimal example to get a ONLYOFFICE DocumentServer running on localhost should look like this

`/etc/nixos/configuration.nix`
```nix
services.onlyoffice = {
  enable = true;
  hostname = "localhost";
  securityNonceFile = "${pkgs.writeText "nixos-test-onlyoffice-nonce.conf" ''
    set $secure_link_secret "nixostest";
  ''}";
};
```

Note the example above leaks the secret into your nix store - you should review a [secrets management approach](Comparison_of_secret_managing_schemes.md) and make sure you pick a unique secret.

## Configuration

### Change default listening port

In case port 80 is already used by a different application, or you're using a different web server than [Nginx](Nginx.md), which is used by the ONLYOFFICE module, you can change the listening port with the following option:

`/etc/nixos/configuration.nix`
```nix
services.nginx.virtualHosts."localhost".listen = [ { addr = "127.0.0.1"; port = 8080; } ];
```

### Caddy web server

> **Warning:** Onlyoffice is very particular about it headers and if there are some missing or different than what upstream expects, a seemingly completely unrelated portion of the software like font rendering can break. The module maintainer can only fully support nginx as this is the only webserver upstream supplies config files for in their docker image

Instead of using the default [Nginx](Nginx.md) web server, a configuration for [Caddy](Caddy.md) might look like this

`/etc/nixos/configuration.nix`
```nix
services.nginx.enable = lib.mkForce false;
users.users.nginx = {
  group = "nginx";
  isSystemUser = true;
};
users.groups.nginx = {};

services.caddy = {
  virtualHosts = {
    "office.example.org".extraConfig = ''
      reverse_proxy http://127.0.0.1:8000 {
        # Required to circumvent bug of Onlyoffice loading mixed non-https content
        header_up X-Forwarded-Proto https
      }
    '';
  };
};
```

The reverse_proxy configuration directly forwards all requests to the ONLYOFFICE server, ignoring the default Nginx vhost.

## Troubleshooting

When using the documentserver from Nextcloud, saving the settings on the Nextcloud UI ("Administration Settings" -> Administration -> ONLYOFFICE)" triggers a round-trip test.

There are two services: onlyoffice-docservice.service and onlyoffice-converter.service. These need to be started after each other: onlyoffice-docservice.service (currently) generates configuration files in /run/onlyoffice, which can take a while. onlyoffice-converter.service then picks these up and uses them.

## Packaging

The notes below are mainly useful for those creating the onlyoffice packages.

### Sourcemaps

To enable sourcemaps for sdkjs and partly web-apps, see <https://github.com/raboof/nixpkgs/commit/0b3b7a9f10565eda44a9b32e1b9bfa5726bf49d3>
