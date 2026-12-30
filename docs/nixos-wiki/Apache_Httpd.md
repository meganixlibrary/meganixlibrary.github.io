---
title: "Apache Httpd"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Apache_Httpd"
license: "MIT"
updated: "2025-06-25"
revision: 23241
categories: ["Server", "Networking"]
---

# Apache Httpd

[Apache Http Server](https://httpd.apache.org/) is a web server developed by the [Apache Software Foundation](https://www.apache.org/).

## Enabling

To enable the Apache HTTP server service on your system, add the following options to your [NixOS system configuration](NixOS_system_configuration.md). Additionally, you may wish to open the appropriate ports in the [firewall](Firewall.md) to allow HTTP and HTTPS traffic.

`/etc/nixos/configuration.nix`
```nix
  services.httpd.enable = true;
  networking.firewall.allowedTCPPorts = [ 80 443 ];
```

Refer to [`services.httpd`](https://search.nixos.org/options?show=services.httpd) for more module configuration options.

## Tips and tricks

### Using ACME certificates

Refer to [NixOS Manual: Chapter - Package Management](https://nixos.org/manual/nixos/stable/#module-security-acme-httpd).

## See also

- [Firewall](Firewall.md)
- [Nginx](Nginx.md)
