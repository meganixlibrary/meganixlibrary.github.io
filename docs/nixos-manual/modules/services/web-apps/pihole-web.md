---
title: "Pi-hole Web Dashboard"
source: "nixos-manual"
url: "https://nixos.org/manual/nixos/stable/#module-services-web-apps-pihole-web"
license: "MIT"
---

# Pi-hole Web Dashboard

The Pi-hole suite provides a web GUI for controlling and monitoring [pihole-FTL](../networking/pihole-ftl.md).

## Configuration

Example configuration:

```nix
{
  services.pihole-web = {
    enable = true;
    ports = [ 80 ];
  };
}
```

The dashboard can be configured using [`services.pihole-ftl.settings`](../../../../nixos-options/services/pihole-ftl.md#servicespihole-ftlsettings), in particular the `webserver` subsection.
