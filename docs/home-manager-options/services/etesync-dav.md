---
title: "services.etesync-dav"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/etesync-dav.html"
license: "MIT"
options: 4
---

# services.etesync-dav

## `services.etesync-dav.enable`

Whether to enable etesync-dav.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/etesync-dav.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/etesync-dav.nix)

## `services.etesync-dav.package`

The etesync-dav package to use.

**Type:** `package`

**Default:**

```nix
pkgs.etesync-dav
```

**Declared in:** [home-manager/modules/services/etesync-dav.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/etesync-dav.nix)

## `services.etesync-dav.serverUrl`

The URL to the etesync server.

**Type:** `string`

**Default:**

```nix
"https://api.etebase.com/partner/etesync/"
```

**Declared in:** [home-manager/modules/services/etesync-dav.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/etesync-dav.nix)

## `services.etesync-dav.settings`

Settings for etesync-dav, passed as environment variables.

**Type:** `attribute set of (string or signed integer)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  ETESYNC_LISTEN_ADDRESS = "localhost";
  ETESYNC_LISTEN_PORT = 37358;
}
```

**Declared in:** [home-manager/modules/services/etesync-dav.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/etesync-dav.nix)
