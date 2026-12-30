---
title: "services.mpris-proxy"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/mpris-proxy.html"
license: "MIT"
options: 2
---

# services.mpris-proxy

## `services.mpris-proxy.enable`

Whether to enable a proxy forwarding Bluetooth MIDI controls via MPRIS2 to control media players.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/mpris-proxy.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/mpris-proxy.nix)

## `services.mpris-proxy.package`

The bluez package to use.

**Type:** `package`

**Default:**

```nix
pkgs.bluez
```

**Declared in:** [home-manager/modules/services/mpris-proxy.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/mpris-proxy.nix)
