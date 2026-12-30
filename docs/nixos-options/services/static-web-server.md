---
title: "services.static-web-server"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.static-web-server"
license: "MIT"
options: 4
---

# services.static-web-server

## `services.static-web-server.enable`

Whether to enable Static Web Server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-servers/static-web-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/static-web-server.nix)

## `services.static-web-server.configuration`

Configuration for Static Web Server. See <https://static-web-server.net/configuration/config-file/>. NOTE: Don't set "host", "port", or "root" here. They will be ignored. Use the top-level "listen" and "root" options instead.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  general = {
    directory-listing = true;
    log-level = "error";
  };
}
```

**Declared in:** [nixos/modules/services/web-servers/static-web-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/static-web-server.nix)

## `services.static-web-server.listen`

The [`systemd.socket(5)`](https://www.freedesktop.org/software/systemd/man/systemd.socket.html) "ListenStream" used in static-web-server.socket. This is equivalent to SWS's "host" and "port" options. See here for specific syntax: <https://www.freedesktop.org/software/systemd/man/systemd.socket.html#ListenStream=>

**Type:** `string`

**Default:**

```nix
"[::]:8787"
```

**Declared in:** [nixos/modules/services/web-servers/static-web-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/static-web-server.nix)

## `services.static-web-server.root`

The location of files for SWS to serve. Equivalent to SWS's "root" config value. NOTE: This folder must exist before starting SWS.

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/web-servers/static-web-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/static-web-server.nix)
