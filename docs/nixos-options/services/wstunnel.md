---
title: "services.wstunnel"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.wstunnel"
license: "MIT"
options: 24
---

# services.wstunnel

## `services.wstunnel.enable`

Whether to enable wstunnel.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/wstunnel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wstunnel.nix)

## `services.wstunnel.clients`

`wstunnel` clients to set up.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  wg-tunnel = {
    connectTo = "wss://wstunnel.server.com:8443";
    localToRemote = [
      "tcp://1212:google.com:443"
      "tcp://2:n.lan:4?proxy_protocol"
    ];
    remoteToLocal = [
      "socks5://[::1]:1212"
      "unix://wstunnel.sock:g.com:443"
    ];
  };
}
```

**Declared in:** [nixos/modules/services/networking/wstunnel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wstunnel.nix)

## `services.wstunnel.clients.<name>.enable`

Whether to enable this `wstunnel` instance.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/wstunnel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wstunnel.nix)

## `services.wstunnel.clients.<name>.package`

The wstunnel package to use.

**Type:** `package`

**Default:**

```nix
pkgs.wstunnel
```

**Declared in:** [nixos/modules/services/networking/wstunnel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wstunnel.nix)

## `services.wstunnel.clients.<name>.addNetBind`

Whether to enable Whether add CAP_NET_BIND_SERVICE to the tunnel service, this should be enabled if you want to bind port \< 1024.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/wstunnel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wstunnel.nix)

## `services.wstunnel.clients.<name>.autoStart`

Whether to enable starting this wstunnel instance automatically.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/wstunnel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wstunnel.nix)

## `services.wstunnel.clients.<name>.connectTo`

Server address and port to connect to.

**Type:** `string`

**Example:**

```nix
"https://wstunnel.server.com:8443"
```

**Declared in:** [nixos/modules/services/networking/wstunnel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wstunnel.nix)

## `services.wstunnel.clients.<name>.environmentFile`

Environment file to be passed to the systemd service. Useful for passing secrets to the service to prevent them from being world-readable in the Nix store. Note however that the secrets are passed to `wstunnel` through the command line, which makes them locally readable for all users of the system at runtime.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/var/lib/secrets/wstunnelSecrets"
```

**Declared in:** [nixos/modules/services/networking/wstunnel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wstunnel.nix)

## `services.wstunnel.clients.<name>.settings`

Command line arguments to pass to `wstunnel`. Attributes of the form `argName = true;` will be translated to `--argName`, and `argName = \"value\"` to `--argName value`.

**Type:** `open submodule of attribute set of (boolean or signed integer or string or list of string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  someNewOption = true;
  someNewOptionWithValue = "someValue";
}
```

**Declared in:** [nixos/modules/services/networking/wstunnel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wstunnel.nix)

## `services.wstunnel.clients.<name>.settings.http-headers`

Custom headers to send in the upgrade request

**Type:** `(list of string) or (attribute set of string) convertible to it`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  X-Some-Header = "some-value";
}
```

**Declared in:** [nixos/modules/services/networking/wstunnel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wstunnel.nix)

## `services.wstunnel.servers`

`wstunnel` servers to set up.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  wg-tunnel = {
    listen = {
      enableHTTPS = true;
      host = "0.0.0.0";
      port = 8080;
    };
    settings = {
      restrict-to = [
        {
          host = "127.0.0.1";
          port = 51820;
        }
      ];
      tls-certificate = "/var/lib/secrets/fullchain.pem";
      tls-private-key = "/var/lib/secrets/key.pem";
    };
  };
}
```

**Declared in:** [nixos/modules/services/networking/wstunnel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wstunnel.nix)

## `services.wstunnel.servers.<name>.enable`

Whether to enable this `wstunnel` instance.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/wstunnel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wstunnel.nix)

## `services.wstunnel.servers.<name>.package`

The wstunnel package to use.

**Type:** `package`

**Default:**

```nix
pkgs.wstunnel
```

**Declared in:** [nixos/modules/services/networking/wstunnel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wstunnel.nix)

## `services.wstunnel.servers.<name>.autoStart`

Whether to enable starting this wstunnel instance automatically.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/wstunnel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wstunnel.nix)

## `services.wstunnel.servers.<name>.environmentFile`

Environment file to be passed to the systemd service. Useful for passing secrets to the service to prevent them from being world-readable in the Nix store. Note however that the secrets are passed to `wstunnel` through the command line, which makes them locally readable for all users of the system at runtime.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/var/lib/secrets/wstunnelSecrets"
```

**Declared in:** [nixos/modules/services/networking/wstunnel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wstunnel.nix)

## `services.wstunnel.servers.<name>.listen`

Address and port to listen on. Setting the port to a value below 1024 will also give the process the required `CAP_NET_BIND_SERVICE` capability.

**Type:** `submodule`

**Default:**

```nix
{ config, ... }:
{
  host = "0.0.0.0";
  port = if config.enableHTTPS then 443 else 80;
}
```

**Declared in:** [nixos/modules/services/networking/wstunnel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wstunnel.nix)

## `services.wstunnel.servers.<name>.listen.enableHTTPS`

Use HTTPS for the tunnel server.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/wstunnel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wstunnel.nix)

## `services.wstunnel.servers.<name>.listen.host`

The hostname.

**Type:** `string`

**Declared in:** [nixos/modules/services/networking/wstunnel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wstunnel.nix)

## `services.wstunnel.servers.<name>.listen.port`

The port.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Declared in:** [nixos/modules/services/networking/wstunnel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wstunnel.nix)

## `services.wstunnel.servers.<name>.settings`

Command line arguments to pass to `wstunnel`. Attributes of the form `argName = true;` will be translated to `--argName`, and `argName = \"value\"` to `--argName value`.

**Type:** `open submodule of attribute set of (boolean or signed integer or string or list of string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  someNewOption = true;
  someNewOptionWithValue = "someValue";
}
```

**Declared in:** [nixos/modules/services/networking/wstunnel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wstunnel.nix)

## `services.wstunnel.servers.<name>.settings.restrict-to`

Restrictions on the connections that the server will accept. For more flexibility, and the possibility to also allow reverse tunnels, look into the `restrict-config` option that takes a path to a yaml file.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    host = "127.0.0.1";
    port = 51820;
  }
]
```

**Declared in:** [nixos/modules/services/networking/wstunnel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wstunnel.nix)

## `services.wstunnel.servers.<name>.settings.restrict-to.*.host`

The hostname.

**Type:** `string`

**Declared in:** [nixos/modules/services/networking/wstunnel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wstunnel.nix)

## `services.wstunnel.servers.<name>.settings.restrict-to.*.port`

The port.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Declared in:** [nixos/modules/services/networking/wstunnel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wstunnel.nix)

## `services.wstunnel.servers.<name>.useACMEHost`

Use a certificate generated by the NixOS ACME module for the given host. Note that this will not generate a new certificate - you will need to do so with `security.acme.certs`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"example.com"
```

**Declared in:** [nixos/modules/services/networking/wstunnel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/wstunnel.nix)
