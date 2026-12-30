---
title: "services.nginx"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.nginx"
license: "MIT"
options: 82
---

# services.nginx

**Parts of this page:**

- [services.nginx.virtualHosts](nginx/virtualHosts.md): 51 options

## `services.nginx.enable`

Whether to enable Nginx Web Server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-servers/nginx/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/default.nix)

## `services.nginx.enableQuicBPF`

Enables routing of QUIC packets using eBPF. When enabled, this allows to support QUIC connection migration. The directive is only supported on Linux 5.7+. Note that enabling this option will make nginx run with extended capabilities that are usually limited to processes running as root namely `CAP_SYS_ADMIN` and `CAP_NET_ADMIN`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-servers/nginx/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/default.nix)

## `services.nginx.enableReload`

Reload nginx when configuration file changes (instead of restart). The configuration file is exposed at `/etc/nginx/nginx.conf`. See also `systemd.services.*.restartIfChanged`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-servers/nginx/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/default.nix)

## `services.nginx.package`

Nginx package to use. This defaults to the stable version. Note that the nginx team recommends to use the mainline version which available in nixpkgs as `nginxMainline`. Supported Nginx forks include `angie` and `openresty`.

**Type:** `package`

**Default:**

```nix
pkgs.nginxStable
```

**Declared in:** [nixos/modules/services/web-servers/nginx/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/default.nix)

## `services.nginx.additionalModules`

Additional [third-party nginx modules](https://www.nginx.com/resources/wiki/modules/) to install. Packaged modules are available in `pkgs.nginxModules`.

**Type:** `list of attribute set of anything`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ pkgs.nginxModules.echo ]
```

**Declared in:** [nixos/modules/services/web-servers/nginx/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/default.nix)

## `services.nginx.appendConfig`

Configuration lines appended to the generated Nginx configuration file. Commonly used by different modules providing http snippets. `appendConfig` can be specified more than once and its value will be concatenated (contrary to `config` which can be set only once).

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/web-servers/nginx/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/default.nix)

## `services.nginx.appendHttpConfig`

Configuration lines to be appended to the generated http block. This is mutually exclusive with using config and httpConfig for specifying the whole http block verbatim.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/web-servers/nginx/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/default.nix)

## `services.nginx.clientMaxBodySize`

Set nginx global client_max_body_size.

**Type:** `string`

**Default:**

```nix
"10m"
```

**Declared in:** [nixos/modules/services/web-servers/nginx/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/default.nix)

## `services.nginx.commonHttpConfig`

With nginx you must provide common http context definitions before they are used, e.g. log_format, resolver, etc. inside of server or location contexts. Use this attribute to set these definitions at the appropriate location.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  resolver 127.0.0.1 valid=5s;
  
  log_format myformat '$remote_addr - $remote_user [$time_local] '
                      '"$request" $status $body_bytes_sent '
                      '"$http_referer" "$http_user_agent"';
''
```

**Declared in:** [nixos/modules/services/web-servers/nginx/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/default.nix)

## `services.nginx.config`

Verbatim `nginx.conf` configuration. This is mutually exclusive to any other config option for `nginx.conf` except for

- [`services.nginx.appendConfig`](#servicesnginxappendconfig)
- [`services.nginx.httpConfig`](#servicesnginxhttpconfig)
- [`services.nginx.logError`](#servicesnginxlogerror)

If additional verbatim config in addition to other options is needed, [`services.nginx.appendConfig`](#servicesnginxappendconfig) should be used instead.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/web-servers/nginx/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/default.nix)

## `services.nginx.defaultHTTPListenPort`

If vhosts do not specify listen.port, use these ports for HTTP by default.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
80
```

**Example:**

```nix
8080
```

**Declared in:** [nixos/modules/services/web-servers/nginx/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/default.nix)

## `services.nginx.defaultListen`

If vhosts do not specify listen, use these addresses by default. This option takes precedence over `defaultListenAddresses` and other listen-related defaults options.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  { addr = "10.0.0.12"; proxyProtocol = true; ssl = true; }
  { addr = "0.0.0.0"; }
  { addr = "[::0]"; }
]
```

**Declared in:** [nixos/modules/services/web-servers/nginx/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/default.nix)

## `services.nginx.defaultListen.*.addr`

IP address.

**Type:** `string`

**Declared in:** [nixos/modules/services/web-servers/nginx/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/default.nix)

## `services.nginx.defaultListen.*.extraParameters`

Extra parameters of this listen directive.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "backlog=1024"
  "deferred"
]
```

**Declared in:** [nixos/modules/services/web-servers/nginx/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/default.nix)

## `services.nginx.defaultListen.*.port`

Port number.

**Type:** `null or 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-servers/nginx/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/default.nix)

## `services.nginx.defaultListen.*.proxyProtocol`

Enable PROXY protocol.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-servers/nginx/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/default.nix)

## `services.nginx.defaultListen.*.ssl`

Enable SSL.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-servers/nginx/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/default.nix)

## `services.nginx.defaultListenAddresses`

If vhosts do not specify listenAddresses, use these addresses by default. This is akin to writing `defaultListen = [ { addr = "0.0.0.0" } ]`.

**Type:** `list of string`

**Default:**

```nix
[ "0.0.0.0" ] ++ lib.optional config.networking.enableIPv6 "[::0]"
```

**Example:**

```nix
[ "10.0.0.12" "[2002:a00:1::]" ]
```

**Declared in:** [nixos/modules/services/web-servers/nginx/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/default.nix)

## `services.nginx.defaultMimeTypes`

Default MIME types for NGINX, as MIME types definitions from NGINX are very incomplete, we use by default the ones bundled in the mailcap package, used by most of the other Linux distributions.

**Type:** `absolute path`

**Default:**

```nix
$''{pkgs.mailcap}/etc/nginx/mime.types
```

**Example:**

```nix
$''{pkgs.nginx}/conf/mime.types
```

**Declared in:** [nixos/modules/services/web-servers/nginx/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/default.nix)

## `services.nginx.defaultSSLListenPort`

If vhosts do not specify listen.port, use these ports for SSL by default.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
443
```

**Example:**

```nix
8443
```

**Declared in:** [nixos/modules/services/web-servers/nginx/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/default.nix)

## `services.nginx.encryptedClientHello.enable`

Whether to enable Encrypted Client Hello extension for TLS 1.3.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-servers/nginx/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/default.nix)

## `services.nginx.encryptedClientHello.configFile`

Path to the file containing both private key and ECHConfig in PEM format.

This file will be generated if it does not exist and [`services.nginx.encryptedClientHello.publicName`](#servicesnginxencryptedclienthellopublicname) is set.

> **Note:** The `ECHConfig` value must be published into a HTTPS resource record (\[RFC 9460\]) so clients can retrieve it before setting up the TLS socket.

[RFC 9460](https://www.rfc-editor.org/info/rfc9460/)

**Type:** `path not in the Nix store`

**Default:**

```nix
"/var/lib/nginx/ech.pem"
```

**Example:**

```nix
"/run/keys/nginx.ech.pem"
```

**Declared in:** [nixos/modules/services/web-servers/nginx/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/default.nix)

## `services.nginx.encryptedClientHello.publicName`

Public name advertised in the ECHConfig.

This name is visible in the outer ClientHello. This is not necessarily the hostname of the requested website.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"ech.example.com"
```

**Declared in:** [nixos/modules/services/web-servers/nginx/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/default.nix)

## `services.nginx.eventsConfig`

Configuration lines to be set inside the events block.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/web-servers/nginx/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/default.nix)

## `services.nginx.experimentalZstdSettings`

Enable alpha quality zstd module with recommended settings. Learn more about compression in Zstd format [here](https://github.com/tokers/zstd-nginx-module).

This adds `pkgs.nginxModules.zstd` to `services.nginx.additionalModules`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-servers/nginx/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/default.nix)

## `services.nginx.group`

Group account under which nginx runs.

**Type:** `string`

**Default:**

```nix
"nginx"
```

**Declared in:** [nixos/modules/services/web-servers/nginx/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/default.nix)

## `services.nginx.httpConfig`

Configuration lines to be set inside the http block. This is mutually exclusive with the structured configuration via virtualHosts and the recommendedXyzSettings configuration options. See appendHttpConfig for appending to the generated http block.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/web-servers/nginx/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/default.nix)

## `services.nginx.logError`

Configures logging. The first parameter defines a file that will store the log. The special value stderr selects the standard error file. Logging to syslog can be configured by specifying the “syslog:” prefix. The second parameter determines the level of logging, and can be one of the following: debug, info, notice, warn, error, crit, alert, or emerg. Log levels above are listed in the order of increasing severity. Setting a certain log level will cause all messages of the specified and more severe log levels to be logged. If this parameter is omitted then error is used.

**Type:** `string`

**Default:**

```nix
"stderr"
```

**Declared in:** [nixos/modules/services/web-servers/nginx/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/default.nix)

## `services.nginx.lua.enable`

Whether to enable Lua scripting in nginx via OpenResty's lua-nginx-module, wiring up `lua_package_path`/`lua_package_cpath` for [`services.nginx.lua.extraPackages`](#servicesnginxluaextrapackages).

Use this to add Lua to a stock nginx. For the full OpenResty platform — required by libraries that depend on its bundled lualib (for example `lua-resty-openidc`, which needs `resty.string` and friends) — set [`services.nginx.package`](#servicesnginxpackage) to `pkgs.openresty` instead; this option then only sets up the search path and leaves OpenResty's built-in Lua module in place .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-servers/nginx/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/default.nix)

## `services.nginx.lua.extraPackages`

Extra Lua packages to put on `lua_package_path` / `lua_package_cpath`, for both stock nginx and `pkgs.openresty`. Packages are selected from `pkgs.luajit_openresty.pkgs`. `lua-resty-core`, which the Lua module requires to start, is added automatically.

**Type:** `function that evaluates to a(n) list of package`

**Default:**

```nix
ps: [ ]
```

**Example:**

```nix
ps: with ps; [ lua-resty-openidc ]
```

**Declared in:** [nixos/modules/services/web-servers/nginx/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/default.nix)

## `services.nginx.mapHashBucketSize`

Sets the bucket size for the map variables hash tables. Default value depends on the processor’s cache line size.

Refer to [the nginx docs on hashes](https://nginx.org/en/docs/hash.html) for more information.

**Type:** `null or (positive integer, meaning >0)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-servers/nginx/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/default.nix)

## `services.nginx.mapHashMaxSize`

Sets the maximum size of the map variables hash tables.

**Type:** `null or (positive integer, meaning >0)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-servers/nginx/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/default.nix)

## `services.nginx.preStart`

Shell commands executed before the service's nginx is started.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/web-servers/nginx/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/default.nix)

## `services.nginx.prependConfig`

Configuration lines prepended to the generated Nginx configuration file. Can for example be used to load modules. `prependConfig` can be specified more than once and its value will be concatenated (contrary to `config` which can be set only once).

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/web-servers/nginx/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/default.nix)

## `services.nginx.proxyCachePath`

Configure a proxy cache path entry. See <https://nginx.org/en/docs/http/ngx_http_proxy_module.html#proxy_cache_path> for documentation.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-servers/nginx/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/default.nix)

## `services.nginx.proxyCachePath.<name>.enable`

Whether to enable this proxy cache path entry.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-servers/nginx/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/default.nix)

## `services.nginx.proxyCachePath.<name>.inactive`

Cached data that has not been accessed for the time specified by the inactive parameter is removed from the cache, regardless of its freshness.

**Type:** `string`

**Default:**

```nix
"10m"
```

**Example:**

```nix
"1d"
```

**Declared in:** [nixos/modules/services/web-servers/nginx/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/default.nix)

## `services.nginx.proxyCachePath.<name>.keysZoneName`

Set name to shared memory zone.

**Type:** `string`

**Default:**

```nix
"cache"
```

**Example:**

```nix
"my_cache"
```

**Declared in:** [nixos/modules/services/web-servers/nginx/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/default.nix)

## `services.nginx.proxyCachePath.<name>.keysZoneSize`

Set size to shared memory zone.

**Type:** `string`

**Default:**

```nix
"10m"
```

**Example:**

```nix
"32m"
```

**Declared in:** [nixos/modules/services/web-servers/nginx/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/default.nix)

## `services.nginx.proxyCachePath.<name>.levels`

The levels parameter defines structure of subdirectories in cache: from 1 to 3, each level accepts values 1 or 2. Can be used any combination of 1 and 2 in these formats: x, x:x and x:x:x.

**Type:** `string`

**Default:**

```nix
"1:2"
```

**Example:**

```nix
"1:2:2"
```

**Declared in:** [nixos/modules/services/web-servers/nginx/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/default.nix)

## `services.nginx.proxyCachePath.<name>.maxSize`

Set maximum cache size

**Type:** `string`

**Default:**

```nix
"1g"
```

**Example:**

```nix
"2048m"
```

**Declared in:** [nixos/modules/services/web-servers/nginx/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/default.nix)

## `services.nginx.proxyCachePath.<name>.useTempPath`

Nginx first writes files that are destined for the cache to a temporary storage area, and the use_temp_path=off directive instructs Nginx to write them to the same directories where they will be cached. Recommended that you set this parameter to off to avoid unnecessary copying of data between file systems.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-servers/nginx/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/default.nix)

## `services.nginx.proxyResolveWhileRunning`

Resolves domains of proxyPass targets at runtime and not only at startup. This can be used as a workaround if nginx fails to start because of not-yet-working DNS.

> **Warning:** `services.nginx.resolver` must be set for this option to work.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-servers/nginx/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/default.nix)

## `services.nginx.proxyTimeout`

Change the proxy related timeouts in recommendedProxySettings.

**Type:** `string`

**Default:**

```nix
"60s"
```

**Example:**

```nix
"20s"
```

**Declared in:** [nixos/modules/services/web-servers/nginx/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/default.nix)

## `services.nginx.recommendedBrotliSettings`

Enable recommended brotli settings. Learn more about compression in Brotli format [here](https://github.com/google/ngx_brotli/).

This adds `pkgs.nginxModules.brotli` to `services.nginx.additionalModules`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-servers/nginx/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/default.nix)

## `services.nginx.recommendedGzipSettings`

Enable recommended gzip settings. Learn more about compression in Gzip format [here](https://docs.nginx.com/nginx/admin-guide/web-server/compression/).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-servers/nginx/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/default.nix)

## `services.nginx.recommendedOptimisation`

Enable recommended optimisation settings.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-servers/nginx/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/default.nix)

## `services.nginx.recommendedProxySettings`

Whether to enable recommended proxy settings if a vhost does not specify the option manually.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-servers/nginx/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/default.nix)

## `services.nginx.recommendedTlsSettings`

Enable recommended TLS settings.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-servers/nginx/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/default.nix)

## `services.nginx.recommendedUwsgiSettings`

Whether to enable recommended uwsgi settings if a vhost does not specify the option manually.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-servers/nginx/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/default.nix)

## `services.nginx.resolver`

Configures name servers used to resolve names of upstream servers into addresses

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-servers/nginx/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/default.nix)

## `services.nginx.resolver.addresses`

List of resolvers to use

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ "[::1]" "127.0.0.1:5353" ]
```

**Declared in:** [nixos/modules/services/web-servers/nginx/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/default.nix)

## `services.nginx.resolver.ipv4`

By default, nginx will look up both IPv4 and IPv6 addresses while resolving. If looking up of IPv4 addresses is not desired, the ipv4=off parameter can be specified.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-servers/nginx/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/default.nix)

## `services.nginx.resolver.ipv6`

By default, nginx will look up both IPv4 and IPv6 addresses while resolving. If looking up of IPv6 addresses is not desired, the ipv6=off parameter can be specified.

**Type:** `boolean`

**Default:**

```nix
config.networking.enableIPv6
```

**Declared in:** [nixos/modules/services/web-servers/nginx/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/default.nix)

## `services.nginx.resolver.valid`

By default, nginx caches answers using the TTL value of a response. An optional valid parameter allows overriding it

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"30s"
```

**Declared in:** [nixos/modules/services/web-servers/nginx/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/default.nix)

## `services.nginx.serverNamesHashBucketSize`

Sets the bucket size for the server names hash tables. Default value depends on the processor’s cache line size.

**Type:** `null or (positive integer, meaning >0)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-servers/nginx/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/default.nix)

## `services.nginx.serverNamesHashMaxSize`

Sets the maximum size of the server names hash tables.

**Type:** `null or (positive integer, meaning >0)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-servers/nginx/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/default.nix)

## `services.nginx.serverTokens`

Show nginx version in headers and error pages.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-servers/nginx/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/default.nix)

## `services.nginx.sslCiphers`

List of available cipher suites to choose from when negotiating TLS sessions.

> **Warning:** This option only handles cipher suites up to TLSv1.2. Use `ssl_conf_command CipherSuites` to configure TLSv1.3 cipher suites.

**Type:** `null or string or list of string`

**Default:**

```nix
[
  "ECDHE-ECDSA-AES128-GCM-SHA256"
  "ECDHE-RSA-AES128-GCM-SHA256"
  "ECDHE-ECDSA-AES256-GCM-SHA384"
  "ECDHE-RSA-AES256-GCM-SHA384"
  "ECDHE-ECDSA-CHACHA20-POLY1305"
  "ECDHE-RSA-CHACHA20-POLY1305"
]
```

**Declared in:** [nixos/modules/services/web-servers/nginx/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/default.nix)

## `services.nginx.sslProtocols`

Allowed TLS protocol versions.

**Type:** `string`

**Default:**

```nix
"TLSv1.2 TLSv1.3"
```

**Example:**

```nix
"TLSv1.3"
```

**Declared in:** [nixos/modules/services/web-servers/nginx/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/default.nix)

## `services.nginx.sso.enable`

Whether to enable nginx-sso service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/nginx-sso.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/nginx-sso.nix)

## `services.nginx.sso.package`

The nginx-sso package to use.

**Type:** `package`

**Default:**

```nix
pkgs.nginx-sso
```

**Declared in:** [nixos/modules/services/security/nginx-sso.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/nginx-sso.nix)

## `services.nginx.sso.configuration`

nginx-sso configuration ([documentation](https://github.com/Luzifer/nginx-sso/wiki/Main-Configuration)) as a Nix attribute set.

Options containing secret data should be set to an attribute set with the singleton attribute `_secret` - a string value set to the path to the file containing the secret value which should be used in the configuration.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  listen = { addr = "127.0.0.1"; port = 8080; };

  providers.token.tokens = {
    myuser = {
      _secret = "/path/to/secret/token.txt"; # File content should be the secret token
    };
  };

  acl = {
    rule_sets = [
      {
        rules = [ { field = "x-application"; equals = "MyApp"; } ];
        allow = [ "myuser" ];
      }
    ];
  };
}
```

**Declared in:** [nixos/modules/services/security/nginx-sso.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/nginx-sso.nix)

## `services.nginx.statusPage`

Enable status page reachable from localhost on http://127.0.0.1/nginx_status.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-servers/nginx/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/default.nix)

## `services.nginx.streamConfig`

Configuration lines to be set inside the stream block.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  server {
    listen 127.0.0.1:53 udp reuseport;
    proxy_timeout 20s;
    proxy_pass 192.168.0.1:53535;
  }
''
```

**Declared in:** [nixos/modules/services/web-servers/nginx/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/default.nix)

## `services.nginx.tailscaleAuth.enable`

Whether to enable tailscale.nginx-auth, to authenticate nginx users via tailscale.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-servers/nginx/tailscale-auth.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/tailscale-auth.nix)

## `services.nginx.tailscaleAuth.package`

Alias of [`services.tailscaleAuth.package`](tailscaleAuth.md#servicestailscaleauthpackage).

**Type:** `package`

**Declared in:** [nixos/modules/services/web-servers/nginx/tailscale-auth.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/tailscale-auth.nix)

## `services.nginx.tailscaleAuth.expectedTailnet`

If you want to prevent node sharing from allowing users to access services across tailnets, declare your expected tailnets domain here.

**Type:** `null or string`

**Default:**

```nix
""
```

**Example:**

```nix
"tailnet012345.ts.net"
```

**Declared in:** [nixos/modules/services/web-servers/nginx/tailscale-auth.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/tailscale-auth.nix)

## `services.nginx.tailscaleAuth.group`

Alias of [`services.tailscaleAuth.group`](tailscaleAuth.md#servicestailscaleauthgroup).

**Type:** `string`

**Declared in:** [nixos/modules/services/web-servers/nginx/tailscale-auth.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/tailscale-auth.nix)

## `services.nginx.tailscaleAuth.socketPath`

Alias of [`services.tailscaleAuth.socketPath`](tailscaleAuth.md#servicestailscaleauthsocketpath).

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/web-servers/nginx/tailscale-auth.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/tailscale-auth.nix)

## `services.nginx.tailscaleAuth.user`

Alias of [`services.tailscaleAuth.user`](tailscaleAuth.md#servicestailscaleauthuser).

**Type:** `string`

**Declared in:** [nixos/modules/services/web-servers/nginx/tailscale-auth.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/tailscale-auth.nix)

## `services.nginx.tailscaleAuth.virtualHosts`

A list of nginx virtual hosts to put behind tailscale.nginx-auth

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/web-servers/nginx/tailscale-auth.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/tailscale-auth.nix)

## `services.nginx.typesHashMaxSize`

Sets the maximum size of the types hash tables (`types_hash_max_size`). It is recommended that the minimum size possible size is used. If `recommendedOptimisation` is disabled, nginx would otherwise fail to start since the mailmap `mime.types` database has more entries than the nginx default value 1024.

**Type:** `positive integer, meaning >0`

**Default:**

```nix
if config.services.nginx.defaultMimeTypes == "${pkgs.mailcap}/etc/nginx/mime.types" then 2688 else 1024
```

**Declared in:** [nixos/modules/services/web-servers/nginx/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/default.nix)

## `services.nginx.upstreams`

Defines a group of servers to use as proxy target.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  backend = {
    extraConfig = ''
      keepalive 16;
    '';
    servers = {
      "backend1.example.com:8080" = {
        weight = 5;
      };
      "backend2.example.com" = {
        fail_timeout = "30s";
        max_fails = 3;
      };
      "backend3.example.com" = { };
      "backup1.example.com" = {
        backup = true;
      };
      "backup2.example.com" = {
        backup = true;
      };
    };
  };
  memcached = {
    servers = {
      "unix:/run/memcached/memcached.sock" = { };
    };
  };
}
```

**Declared in:** [nixos/modules/services/web-servers/nginx/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/default.nix)

## `services.nginx.upstreams.<name>.extraConfig`

These lines go to the end of the upstream verbatim.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/web-servers/nginx/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/default.nix)

## `services.nginx.upstreams.<name>.servers`

Defines the address and other parameters of the upstream servers. See [the documentation](https://nginx.org/en/docs/http/ngx_http_upstream_module.html#server) for the available parameters.

**Type:** `attribute set of (open submodule of attribute set of (boolean or signed integer or string))`

**Default:**

```nix
{ }
```

**Example:**

see [`services.nginx.upstreams`](#servicesnginxupstreams)

**Declared in:** [nixos/modules/services/web-servers/nginx/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/default.nix)

## `services.nginx.upstreams.<name>.servers.<name>.backup`

Marks the server as a backup server. It will be passed requests when the primary servers are unavailable.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-servers/nginx/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/default.nix)

## `services.nginx.user`

User account under which nginx runs.

**Type:** `string`

**Default:**

```nix
"nginx"
```

**Declared in:** [nixos/modules/services/web-servers/nginx/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/default.nix)

## `services.nginx.uwsgiResolveWhileRunning`

Resolves domains of uwsgi targets at runtime and not only at start, you have to set services.nginx.resolver, too.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-servers/nginx/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/default.nix)

## `services.nginx.uwsgiTimeout`

Change the uwsgi related timeouts in recommendedUwsgiSettings.

**Type:** `string`

**Default:**

```nix
"60s"
```

**Example:**

```nix
"20s"
```

**Declared in:** [nixos/modules/services/web-servers/nginx/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/default.nix)

## `services.nginx.validateConfigFile`

Whether to enable validating configuration with pkgs.writeNginxConfig.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-servers/nginx/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/default.nix)

## `services.nginx.workerProcesses`

Defines the number of worker processes.

**Type:** `positive integer, meaning >0, or value "auto" (singular enum)`

**Default:**

```nix
"auto"
```

**Declared in:** [nixos/modules/services/web-servers/nginx/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/nginx/default.nix)
