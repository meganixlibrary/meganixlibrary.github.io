---
title: "services.owncloud-client"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/owncloud-client.html"
license: "MIT"
options: 2
---

# services.owncloud-client

## `services.owncloud-client.enable`

Whether to enable Owncloud Client.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/owncloud-client.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/owncloud-client.nix)

## `services.owncloud-client.package`

The owncloud-client package to use.

**Type:** `package`

**Default:**

```nix
pkgs.owncloud-client
```

**Declared in:** [home-manager/modules/services/owncloud-client.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/owncloud-client.nix)
