---
title: "services.sabnzbd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.sabnzbd"
license: "MIT"
options: 43
---

# services.sabnzbd

## `services.sabnzbd.enable`

Whether to enable the sabnzbd server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/sabnzbd](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/sabnzbd)

## `services.sabnzbd.package`

The sabnzbd package to use.

**Type:** `package`

**Default:**

```nix
pkgs.sabnzbd
```

**Declared in:** [nixos/modules/services/networking/sabnzbd](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/sabnzbd)

## `services.sabnzbd.allowConfigWrite`

By default we create the sabnzbd configuration read-only, which keeps the nixos configuration as the single source of truth. If you want to enable configuration of sabnzbd via the web interface or use options that require a writeable configuration, such as quota tracking, enable this option.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/sabnzbd](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/sabnzbd)

## `services.sabnzbd.configFile`

Path to config file (deprecated, use `settings` instead and set this value to null)

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/sabnzbd](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/sabnzbd)

## `services.sabnzbd.group`

Group to run the service as

**Type:** `string`

**Default:**

```nix
"sabnzbd"
```

**Declared in:** [nixos/modules/services/networking/sabnzbd](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/sabnzbd)

## `services.sabnzbd.openFirewall`

Open ports in the firewall for the sabnzbd web interface

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/sabnzbd](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/sabnzbd)

## `services.sabnzbd.secretFiles`

Path to a list of ini file containing confidential settings such as credentials. Settings here will be merged with the rest of the configuration (with the secret settings taking precedence in case of conflicts, and files that occur later in this list taking precedence over those that occur earlier). Recommended settings:

- misc.api_key, misc.nzb_key, misc.username, misc.password
- misc.email_account, misc.email_pwd if email alerts are enabled
- servers.\<name>.username, servers.\<name>.password

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/sabnzbd](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/sabnzbd)

## `services.sabnzbd.secretValues`

Attrset of patterns in the settings that should be replaced at runtime, just before the service starts, with values read from the given files. The files must be readable by the service user.

Compared to the secretFiles option, secretValues allows having the full settings structure in Nix, and only externalizing the secret values themselves.

**Type:** `attribute set of absolute path`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "@my_server_password@" = "/run/secrets/my_server_password";
  "@my_server_username@" = "/run/secrets/my_server_username";
  "@sabnzbd_api_key@" = "/run/secrets/sabnzbd_api_key";
  "@sabnzbd_nzb_key@" = "/run/secrets/sabnzbd_nzb_key";
}
```

**Declared in:** [nixos/modules/services/networking/sabnzbd](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/sabnzbd)

## `services.sabnzbd.settings`

The sabnzbd configuration (see also [sabnzbd's wiki](https://sabnzbd.org/wiki/configuration/4.5/configure) for extra documentation)

**Type:** `open submodule of (ConfigObj mapping value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/sabnzbd](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/sabnzbd)

## `services.sabnzbd.settings.misc.enable_https`

Whether to enable HTTPS for the web UI

**Type:** `boolean`

**Default:**

```nix
"cfg.settings.misc.https_cert != null"
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/sabnzbd](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/sabnzbd)

## `services.sabnzbd.settings.misc.bandwidth_max`

Maximum bandwidth in bytes(!)/sec (supports prefixes). Use in conjunction with `bandwidth_perc` to set a bandwidth limit. Empty string disables limit.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"50MB/s"
```

**Declared in:** [nixos/modules/services/networking/sabnzbd](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/sabnzbd)

## `services.sabnzbd.settings.misc.bandwidth_perc`

Percentage of `bandwidth_max` that sabnzbd is allowed to use. 0 means no limit.

**Type:** `signed integer`

**Default:**

```nix
0
```

**Example:**

```nix
50
```

**Declared in:** [nixos/modules/services/networking/sabnzbd](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/sabnzbd)

## `services.sabnzbd.settings.misc.cache_limit`

Size of the RAM cache, in bytes (prefixes supported). Sabnzbd recommends 25% of available RAM. Empty means no cache.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"500M"
```

**Declared in:** [nixos/modules/services/networking/sabnzbd](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/sabnzbd)

## `services.sabnzbd.settings.misc.email_endjob`

Whether to send emails on job completion. Values are: 0, 'never' -- Never 1, 'always' -- Always 2, 'on error' -- On error

**Type:** `(one of 1, 0, 2) or (one of "always", "never", "on error") convertible to it`

**Default:**

```nix
"if cfg.settings.misc.email_server != \"\" then \"on error\" else \"never\""
```

**Declared in:** [nixos/modules/services/networking/sabnzbd](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/sabnzbd)

## `services.sabnzbd.settings.misc.email_from`

'From:' field for emails (needs to be an address)

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/sabnzbd](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/sabnzbd)

## `services.sabnzbd.settings.misc.email_full`

Whether to send alerts for full disks

**Type:** `boolean`

**Default:**

```nix
"cfg.settings.misc.email_server != \"\""
```

**Declared in:** [nixos/modules/services/networking/sabnzbd](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/sabnzbd)

## `services.sabnzbd.settings.misc.email_rss`

Whether to send alerts for jobs added by RSS feeds

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/sabnzbd](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/sabnzbd)

## `services.sabnzbd.settings.misc.email_server`

SMTP server for email alerts (server:host)

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/sabnzbd](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/sabnzbd)

## `services.sabnzbd.settings.misc.email_to`

Receiving address for email alerts

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/sabnzbd](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/sabnzbd)

## `services.sabnzbd.settings.misc.host`

Address for the Web UI to listen on for incoming connections.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Example:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/networking/sabnzbd](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/sabnzbd)

## `services.sabnzbd.settings.misc.html_login`

Prompt for login with an html login mask if enabled, otherwise prompt for basic auth (useful for SSO)

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/sabnzbd](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/sabnzbd)

## `services.sabnzbd.settings.misc.https_cert`

Path to the TLS certificate for the web UI. If not set and https is enabled, a self-signed certificate will be generated.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
${config.acme.certs.${domain}.directory}/fullchain.pem
```

**Declared in:** [nixos/modules/services/networking/sabnzbd](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/sabnzbd)

## `services.sabnzbd.settings.misc.https_key`

Path to the TLS key for the web UI. If not set and https is enabled, a self-signed certificate will be generated

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
${config.acme.certs.${domain}.directory}/key.pem
```

**Declared in:** [nixos/modules/services/networking/sabnzbd](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/sabnzbd)

## `services.sabnzbd.settings.misc.inet_exposure`

Restrictions for access from non-local IP addresses. Values are: 0, 'none' -- no access 1, 'api (add nzbs)' -- api access only, only add nzb files 2, 'api (no config)' -- api access only, config changes not allowed 3, 'api (full)' -- api access only, full api access 4, 'api+web (auth needed)' -- api and web ui, login required always 5, 'api+web (locally no auth)' -- api and web ui, login required from non-local IPs only

**Type:** `(one of 1, 3, 2, 4, 5, 0) or (one of "api (add nzbs)", "api (full)", "api (no config)", "api+web (auth needed)", "api+web (locally no auth)", "none") convertible to it`

**Default:**

```nix
"none"
```

**Declared in:** [nixos/modules/services/networking/sabnzbd](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/sabnzbd)

## `services.sabnzbd.settings.misc.port`

Port for the Web UI to listen on for incoming connections.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8080
```

**Example:**

```nix
12345
```

**Declared in:** [nixos/modules/services/networking/sabnzbd](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/sabnzbd)

## `services.sabnzbd.settings.ntfosd`

NotifyOSD settings

**Type:** `open submodule of (ConfigObj mapping value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/sabnzbd](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/sabnzbd)

## `services.sabnzbd.settings.ntfosd.ntfosd_enable`

Whether to enable NotifyOSD alerts. Does not really make sense in a server environment, hence we default to false despite upstream's default true.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/sabnzbd](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/sabnzbd)

## `services.sabnzbd.settings.servers`

Usenet provider specification

**Type:** `attribute set of (open submodule of (ConfigObj mapping value))`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/sabnzbd](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/sabnzbd)

## `services.sabnzbd.settings.servers.<name>.enable`

Enable this server by default

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/sabnzbd](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/sabnzbd)

## `services.sabnzbd.settings.servers.<name>.connections`

Number of parallel connections permitted by the server.

**Type:** `signed integer`

**Default:**

```nix
8
```

**Example:**

```nix
50
```

**Declared in:** [nixos/modules/services/networking/sabnzbd](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/sabnzbd)

## `services.sabnzbd.settings.servers.<name>.displayname`

Human-friendly description of the server

**Type:** `string`

**Example:**

```nix
"Example News Provider"
```

**Declared in:** [nixos/modules/services/networking/sabnzbd](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/sabnzbd)

## `services.sabnzbd.settings.servers.<name>.expire_date`

If Notifications are enabled and an expiry date is set, warn 5 days before expiry. This setting does not automatically disable the server. Expected format: yyyy-mm-dd

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/sabnzbd](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/sabnzbd)

## `services.sabnzbd.settings.servers.<name>.host`

Hostname of the server

**Type:** `string`

**Example:**

```nix
"news.example.com"
```

**Declared in:** [nixos/modules/services/networking/sabnzbd](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/sabnzbd)

## `services.sabnzbd.settings.servers.<name>.name`

The name of the server

**Type:** `string`

**Example:**

```nix
"Example News Provider"
```

**Declared in:** [nixos/modules/services/networking/sabnzbd](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/sabnzbd)

## `services.sabnzbd.settings.servers.<name>.optional`

In case of connection failures, temporarily disable this server. (See sabnzbd's documentation for usage guides).

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/sabnzbd](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/sabnzbd)

## `services.sabnzbd.settings.servers.<name>.port`

Port of the server

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
563
```

**Example:**

```nix
443
```

**Declared in:** [nixos/modules/services/networking/sabnzbd](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/sabnzbd)

## `services.sabnzbd.settings.servers.<name>.priority`

Priority of this servers. Servers are queried in order of priority, from highest (0) to lowest (100).

**Type:** `signed integer`

**Default:**

```nix
0
```

**Declared in:** [nixos/modules/services/networking/sabnzbd](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/sabnzbd)

## `services.sabnzbd.settings.servers.<name>.required`

In case of connection failures, wait for the server to come back online instead of skipping it.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/sabnzbd](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/sabnzbd)

## `services.sabnzbd.settings.servers.<name>.ssl`

Whether the server supports TLS

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/sabnzbd](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/sabnzbd)

## `services.sabnzbd.settings.servers.<name>.ssl_verify`

Level of TLS verification. Supported values: 3, 'strict' -- strict (normal) verification 2, 'allow injection' -- allow locally injected certificates 0, 'none' -- no verification

**Type:** `(one of 2, 0, 3) or (one of "allow injection", "none", "strict") convertible to it`

**Default:**

```nix
"strict"
```

**Declared in:** [nixos/modules/services/networking/sabnzbd](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/sabnzbd)

## `services.sabnzbd.settings.servers.<name>.timeout`

Time, in seconds, to wait for a response before attempting error recovery.

**Type:** `signed integer`

**Default:**

```nix
60
```

**Declared in:** [nixos/modules/services/networking/sabnzbd](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/sabnzbd)

## `services.sabnzbd.stateDir`

State directory of the service under /var/lib/

**Type:** `string`

**Default:**

```nix
"sabnzbd"
```

**Declared in:** [nixos/modules/services/networking/sabnzbd](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/sabnzbd)

## `services.sabnzbd.user`

User to run the service as

**Type:** `string`

**Default:**

```nix
"sabnzbd"
```

**Declared in:** [nixos/modules/services/networking/sabnzbd](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/sabnzbd)
