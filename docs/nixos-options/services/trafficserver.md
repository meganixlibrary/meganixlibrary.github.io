---
title: "services.trafficserver"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.trafficserver"
license: "MIT"
options: 17
---

# services.trafficserver

## `services.trafficserver.enable`

Whether to enable Apache Traffic Server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-servers/trafficserver/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/trafficserver/default.nix)

## `services.trafficserver.cache`

Caching rules that overrule the origin's caching policy.

Consult the [upstream documentation](https://docs.trafficserver.apache.org/en/latest/admin-guide/files/cache.config.en.html) for more details.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
"dest_domain=example.com suffix=js action=never-cache"
```

**Declared in:** [nixos/modules/services/web-servers/trafficserver/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/trafficserver/default.nix)

## `services.trafficserver.hosting`

Partition the cache according to origin server or domain

Consult the [ upstream documentation](https://docs.trafficserver.apache.org/en/latest/admin-guide/files/hosting.config.en.html) for more details.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
"domain=example.com volume=1"
```

**Declared in:** [nixos/modules/services/web-servers/trafficserver/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/trafficserver/default.nix)

## `services.trafficserver.ipAllow`

Control client access to Traffic Server and Traffic Server connections to upstream servers.

Consult the [upstream documentation](https://docs.trafficserver.apache.org/en/latest/admin-guide/files/ip_allow.yaml.en.html) for more details.

**Type:** `null or YAML 1.1 value`

**Default:**

upstream defaults

**Example:**

```nix
{
  ip_allow = [{
    apply = "in";
    ip_addrs = "127.0.0.1";
    action = "allow";
    methods = "ALL";
  }];
}
```

**Declared in:** [nixos/modules/services/web-servers/trafficserver/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/trafficserver/default.nix)

## `services.trafficserver.logging`

Configure logs.

Consult the [upstream documentation](https://docs.trafficserver.apache.org/en/latest/admin-guide/files/logging.yaml.en.html) for more details.

**Type:** `null or YAML 1.1 value`

**Default:**

upstream defaults

**Example:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-servers/trafficserver/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/trafficserver/default.nix)

## `services.trafficserver.parent`

Identify the parent proxies used in an cache hierarchy.

Consult the [upstream documentation](https://docs.trafficserver.apache.org/en/latest/admin-guide/files/parent.config.en.html) for more details.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  dest_domain=. method=get parent="p1.example:8080; p2.example:8080" round_robin=true
''
```

**Declared in:** [nixos/modules/services/web-servers/trafficserver/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/trafficserver/default.nix)

## `services.trafficserver.plugins`

Controls run-time loadable plugins available to Traffic Server, as well as their configuration.

Consult the [upstream documentation](https://docs.trafficserver.apache.org/en/latest/admin-guide/files/plugin.config.en.html) for more details.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/web-servers/trafficserver/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/trafficserver/default.nix)

## `services.trafficserver.plugins.*.arg`

arguments to pass to the plugin

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"--header=ATS-My-Debug"
```

**Declared in:** [nixos/modules/services/web-servers/trafficserver/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/trafficserver/default.nix)

## `services.trafficserver.plugins.*.path`

Path to plugin. The path can either be absolute, or relative to the plugin directory.

**Type:** `string`

**Example:**

```nix
"xdebug.so"
```

**Declared in:** [nixos/modules/services/web-servers/trafficserver/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/trafficserver/default.nix)

## `services.trafficserver.records`

List of configurable variables used by Traffic Server.

Consult the [ upstream documentation](https://docs.trafficserver.apache.org/en/latest/admin-guide/files/records.config.en.html) for more details.

**Type:** `Traffic Server records value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  proxy = {
    config = {
      proxy_name = "my_server";
    };
  };
}
```

**Declared in:** [nixos/modules/services/web-servers/trafficserver/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/trafficserver/default.nix)

## `services.trafficserver.remap`

URL remapping rules used by Traffic Server.

Consult the [ upstream documentation](https://docs.trafficserver.apache.org/en/latest/admin-guide/files/remap.config.en.html) for more details.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
"map http://from.example http://origin.example"
```

**Declared in:** [nixos/modules/services/web-servers/trafficserver/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/trafficserver/default.nix)

## `services.trafficserver.sni`

Configure aspects of TLS connection handling for both inbound and outbound connections.

Consult the [upstream documentation](https://docs.trafficserver.apache.org/en/latest/admin-guide/files/sni.yaml.en.html) for more details.

**Type:** `null or YAML 1.1 value`

**Default:**

```nix
null
```

**Example:**

```nix
{
  sni = [{
    fqdn = "no-http2.example.com";
    https = "off";
  }];
}
```

**Declared in:** [nixos/modules/services/web-servers/trafficserver/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/trafficserver/default.nix)

## `services.trafficserver.splitDns`

Specify the DNS server that Traffic Server should use under specific conditions.

Consult the [ upstream documentation](https://docs.trafficserver.apache.org/en/latest/admin-guide/files/splitdns.config.en.html) for more details.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  dest_domain=internal.corp.example named="255.255.255.255:212 255.255.255.254" def_domain=corp.example search_list="corp.example corp1.example"
  dest_domain=!internal.corp.example named=255.255.255.253
''
```

**Declared in:** [nixos/modules/services/web-servers/trafficserver/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/trafficserver/default.nix)

## `services.trafficserver.sslMulticert`

Configure SSL server certificates to terminate the SSL sessions.

Consult the [ upstream documentation](https://docs.trafficserver.apache.org/en/latest/admin-guide/files/ssl_multicert.config.en.html) for more details.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
"dest_ip=* ssl_cert_name=default.pem"
```

**Declared in:** [nixos/modules/services/web-servers/trafficserver/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/trafficserver/default.nix)

## `services.trafficserver.storage`

List all the storage that make up the Traffic Server cache.

Consult the [ upstream documentation](https://docs.trafficserver.apache.org/en/latest/admin-guide/files/storage.config.en.html) for more details.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
"/var/cache/trafficserver 256M"
```

**Example:**

```nix
"/dev/disk/by-id/XXXXX volume=1"
```

**Declared in:** [nixos/modules/services/web-servers/trafficserver/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/trafficserver/default.nix)

## `services.trafficserver.strategies`

Specify the next hop proxies used in an cache hierarchy and the algorithms used to select the next proxy.

Consult the [ upstream documentation](https://docs.trafficserver.apache.org/en/latest/admin-guide/files/strategies.yaml.en.html) for more details.

**Type:** `null or YAML 1.1 value`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-servers/trafficserver/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/trafficserver/default.nix)

## `services.trafficserver.volume`

Manage cache space more efficiently and restrict disk usage by creating cache volumes of different sizes.

Consult the [ upstream documentation](https://docs.trafficserver.apache.org/en/latest/admin-guide/files/volume.config.en.html) for more details.

**Type:** `null or YAML 1.1 value`

**Default:**

```nix
""
```

**Example:**

```nix
"volume=1 scheme=http size=20%"
```

**Declared in:** [nixos/modules/services/web-servers/trafficserver/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/trafficserver/default.nix)
