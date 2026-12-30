---
title: "services.osmscout-server"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/osmscout-server.html"
license: "MIT"
options: 5
---

# services.osmscout-server

## `services.osmscout-server.enable`

Whether to enable OSM Scout Server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/osmscout-server.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/osmscout-server.nix)

## `services.osmscout-server.package`

The osmscout-server package to use.

**Type:** `package`

**Default:**

```nix
pkgs.osmscout-server
```

**Declared in:** [home-manager/modules/services/osmscout-server.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/osmscout-server.nix)

## `services.osmscout-server.network.listenAddress`

The address for the server to listen on.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [home-manager/modules/services/osmscout-server.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/osmscout-server.nix)

## `services.osmscout-server.network.port`

The TCP port on which the server will listen.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8553
```

**Declared in:** [home-manager/modules/services/osmscout-server.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/osmscout-server.nix)

## `services.osmscout-server.network.startWhenNeeded`

Enable systemd socket activation.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/services/osmscout-server.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/osmscout-server.nix)
