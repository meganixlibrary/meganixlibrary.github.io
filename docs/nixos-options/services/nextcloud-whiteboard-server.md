---
title: "services.nextcloud-whiteboard-server"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.nextcloud-whiteboard-server"
license: "MIT"
options: 4
---

# services.nextcloud-whiteboard-server

## `services.nextcloud-whiteboard-server.enable`

Whether to enable Nextcloud backend server for the Whiteboard app.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud-whiteboard-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud-whiteboard-server.nix)

## `services.nextcloud-whiteboard-server.package`

The nextcloud-whiteboard-server package to use.

**Type:** `package`

**Default:**

```nix
pkgs.nextcloud-whiteboard-server
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud-whiteboard-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud-whiteboard-server.nix)

## `services.nextcloud-whiteboard-server.secrets`

A list of files containing the various secrets. Should be in the format expected by systemd's `EnvironmentFile` directory.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud-whiteboard-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud-whiteboard-server.nix)

## `services.nextcloud-whiteboard-server.settings`

Settings to configure backend server. Especially the Nextcloud host url has to be set. The required environment variable `JWT_SECRET_KEY` should be set via the secrets option.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  NEXTCLOUD_URL = "https://nextcloud.example.org";
}
```

**Declared in:** [nixos/modules/services/web-apps/nextcloud-whiteboard-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/nextcloud-whiteboard-server.nix)
