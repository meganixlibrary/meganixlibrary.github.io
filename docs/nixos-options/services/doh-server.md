---
title: "services.doh-server"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.doh-server"
license: "MIT"
options: 14
---

# services.doh-server

## `services.doh-server.enable`

Whether to enable DNS-over-HTTPS server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/doh-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/doh-server.nix)

## `services.doh-server.package`

The dns-over-https package to use.

**Type:** `package`

**Default:**

```nix
pkgs.dns-over-https
```

**Declared in:** [nixos/modules/services/networking/doh-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/doh-server.nix)

## `services.doh-server.configFile`

The config file for the doh-server. Setting this option will override any configuration applied by the `settings` option.

**Type:** `absolute path`

**Example:**

```nix
"/path/to/doh-server.conf"
```

**Declared in:** [nixos/modules/services/networking/doh-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/doh-server.nix)

## `services.doh-server.settings`

Configuration of doh-server in toml. See example in <https://github.com/m13253/dns-over-https/blob/master/doh-server/doh-server.conf>

**Type:** `open submodule of (TOML value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  listen = [
    ":8153"
  ];
  upstream = [
    "udp:127.0.0.1:53"
  ];
}
```

**Declared in:** [nixos/modules/services/networking/doh-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/doh-server.nix)

## `services.doh-server.settings.ecs_allow_non_global_ip`

By default, non global IP addresses are never forwarded to upstream servers. This is to prevent two things from happening:

1.  the upstream server knowing your private LAN addresses;
2.  the upstream server unable to provide geographically near results, or even fail to provide any result. However, if you are deploying a split tunnel corporation network environment, or for any other reason you want to inhibit this behavior and allow local (eg RFC1918) address to be forwarded, change the following option to "true".

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/doh-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/doh-server.nix)

## `services.doh-server.settings.ecs_use_precise_ip`

If ECS is added to the request, let the full IP address or cap it to 24 or 128 mask. This option is to be used only on private networks where knowledge of the terminal endpoint may be required for security purposes (eg. DNS Firewalling). Not a good option on the internet where IP address may be used to identify the user and not only the approximate location.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/doh-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/doh-server.nix)

## `services.doh-server.settings.listen`

HTTP listen address and port

**Type:** `list of string`

**Default:**

```nix
[
  "127.0.0.1:8053"
  "[::1]:8053"
]
```

**Example:**

```nix
[
  ":443"
]
```

**Declared in:** [nixos/modules/services/networking/doh-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/doh-server.nix)

## `services.doh-server.settings.log_guessed_client_ip`

Enable log IP from HTTPS-reverse proxy header: X-Forwarded-For or X-Real-IP Note: http uri/useragent log cannot be controlled by this config

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/doh-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/doh-server.nix)

## `services.doh-server.settings.path`

HTTP path for resolve application

**Type:** `string`

**Default:**

```nix
"/dns-query"
```

**Example:**

```nix
"/dns-query"
```

**Declared in:** [nixos/modules/services/networking/doh-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/doh-server.nix)

## `services.doh-server.settings.timeout`

Upstream timeout

**Type:** `signed integer`

**Default:**

```nix
10
```

**Example:**

```nix
15
```

**Declared in:** [nixos/modules/services/networking/doh-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/doh-server.nix)

## `services.doh-server.settings.tries`

Number of tries if upstream DNS fails

**Type:** `signed integer`

**Default:**

```nix
3
```

**Example:**

```nix
5
```

**Declared in:** [nixos/modules/services/networking/doh-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/doh-server.nix)

## `services.doh-server.settings.upstream`

Upstream DNS resolver. If multiple servers are specified, a random one will be chosen each time. You can use "udp", "tcp" or "tcp-tls" for the type prefix. For "udp", UDP will first be used, and switch to TCP when the server asks to or the response is too large. For "tcp", only TCP will be used. For "tcp-tls", DNS-over-TLS (RFC 7858) will be used to secure the upstream connection.

**Type:** `list of string`

**Default:**

```nix
[
  "udp:1.1.1.1:53"
  "udp:1.0.0.1:53"
  "udp:8.8.8.8:53"
  "udp:8.8.4.4:53"
]
```

**Example:**

```nix
[
  "udp:127.0.0.1:53"
]
```

**Declared in:** [nixos/modules/services/networking/doh-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/doh-server.nix)

## `services.doh-server.settings.verbose`

Enable logging

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/doh-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/doh-server.nix)

## `services.doh-server.useACMEHost`

A host of an existing Let's Encrypt certificate to use. *Note that this option does not create any certificates, nor it does add subdomains to existing ones – you will need to create them manually using [`security.acme.certs`](../security/acme.md#securityacmecerts).*

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"doh.example.com"
```

**Declared in:** [nixos/modules/services/networking/doh-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/doh-server.nix)
