---
title: "services.nextcloud-client"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/nextcloud-client.html"
license: "MIT"
options: 3
---

# services.nextcloud-client

## `services.nextcloud-client.enable`

Whether to enable Nextcloud Client.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/nextcloud-client.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/nextcloud-client.nix)

## `services.nextcloud-client.package`

The nextcloud-client package to use.

**Type:** `package`

**Default:**

```nix
pkgs.nextcloud-client
```

**Declared in:** [home-manager/modules/services/nextcloud-client.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/nextcloud-client.nix)

## `services.nextcloud-client.startInBackground`

Whether to start the Nextcloud client in the background.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/services/nextcloud-client.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/nextcloud-client.nix)
