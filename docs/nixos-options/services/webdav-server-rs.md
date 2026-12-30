---
title: "services.webdav-server-rs"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.webdav-server-rs"
license: "MIT"
options: 6
---

# services.webdav-server-rs

## `services.webdav-server-rs.enable`

Whether to enable WebDAV server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/network-filesystems/webdav-server-rs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/webdav-server-rs.nix)

## `services.webdav-server-rs.configFile`

Path to config file. If this option is set, it will override any configuration done in services.webdav-server-rs.settings.

**Type:** `absolute path`

**Default:**

```nix
"Config file generated from services.webdav-server-rs.settings"
```

**Example:**

```nix
"/etc/webdav-server.toml"
```

**Declared in:** [nixos/modules/services/network-filesystems/webdav-server-rs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/webdav-server-rs.nix)

## `services.webdav-server-rs.debug`

Enable debug mode.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/network-filesystems/webdav-server-rs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/webdav-server-rs.nix)

## `services.webdav-server-rs.group`

Group to run under when setuid is not enabled.

**Type:** `string`

**Default:**

```nix
"webdav"
```

**Declared in:** [nixos/modules/services/network-filesystems/webdav-server-rs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/webdav-server-rs.nix)

## `services.webdav-server-rs.settings`

Attrset that is converted and passed as config file. Available options can be found at [here](https://github.com/miquels/webdav-server-rs/blob/master/webdav-server.toml).

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  server.listen = [ "0.0.0.0:4918" "[::]:4918" ];
  accounts = {
    auth-type = "htpasswd.default";
    acct-type = "unix";
  };
  htpasswd.default = {
    htpasswd = "/etc/htpasswd";
  };
  location = [
    {
      route = [ "/public/*path" ];
      directory = "/srv/public";
      handler = "filesystem";
      methods = [ "webdav-ro" ];
      autoindex = true;
      auth = "false";
    }
    {
      route = [ "/user/:user/*path" ];
      directory = "~";
      handler = "filesystem";
      methods = [ "webdav-rw" ];
      autoindex = true;
      auth = "true";
      setuid = true;
    }
  ];
}
```

**Declared in:** [nixos/modules/services/network-filesystems/webdav-server-rs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/webdav-server-rs.nix)

## `services.webdav-server-rs.user`

User to run under when setuid is not enabled.

**Type:** `string`

**Default:**

```nix
"webdav"
```

**Declared in:** [nixos/modules/services/network-filesystems/webdav-server-rs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/webdav-server-rs.nix)
