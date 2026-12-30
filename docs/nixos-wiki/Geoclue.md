---
title: "Geoclue"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Geoclue"
license: "MIT"
updated: "2026-12-14"
revision: 35892
---

# Geoclue

[Geoclue](https://gitlab.freedesktop.org/geoclue/geoclue) is a D-Bus geoinformation service. Geoclue can give you a location based on device GPS, a GPS of a device on your network, 3G modems, GeoIP, or WiFi.

Many of these may require additional setup, such as WiFi which once relied on [Mozilla Location Service](https://wiki.mozilla.org/CloudServices/Location), but that service is now retired. It now currently uses [beaconDB](https://beacondb.net/) as the default provider. It can be changed through the `geoProviderUrl` option. Other options may be found under [services.geoclue2](https://search.nixos.org/options?query=services.geoclue2).

## Configuration

Example:

`/etc/nixos/configuration.nix`
```nix
# Set Geoclue as the default location provider
location.provider = "geoclue2";

# Enable Geoclue
services.geoclue2 = {
  enable = true;
};
```
