---
title: "services.create_ap"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.create_ap"
license: "MIT"
options: 2
---

# services.create_ap

## `services.create_ap.enable`

Whether to enable setting up wifi hotspots using create_ap.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/create_ap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/create_ap.nix)

## `services.create_ap.settings`

Configuration for `create_ap`. See [upstream example configuration](https://raw.githubusercontent.com/lakinduakash/linux-wifi-hotspot/master/src/scripts/create_ap.conf) for supported values.

**Type:** `attribute set of (signed integer or boolean or string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  INTERNET_IFACE = "eth0";
  PASSPHRASE = "12345678";
  SSID = "My Wifi Hotspot";
  WIFI_IFACE = "wlan0";
}
```

**Declared in:** [nixos/modules/services/networking/create_ap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/create_ap.nix)
