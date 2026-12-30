---
title: "services.pdns-recursor"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.pdns-recursor"
license: "MIT"
options: 16
---

# services.pdns-recursor

## `services.pdns-recursor.enable`

Whether to enable PowerDNS Recursor, a recursive DNS server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/pdns-recursor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/pdns-recursor.nix)

## `services.pdns-recursor.api.enable`

Whether to enable the built-in webserver. It serves the REST API (which additionally needs an API key set via `services.pdns-recursor.settings.webservice.api_key`) and, at `/metrics`, statistics in Prometheus format. Without this the `api.address`, `api.port` and `api.allowFrom` options have no effect, as the webserver stays disabled.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/pdns-recursor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/pdns-recursor.nix)

## `services.pdns-recursor.api.address`

IP address Recursor REST API server will bind to.

**Type:** `string`

**Default:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/networking/pdns-recursor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/pdns-recursor.nix)

## `services.pdns-recursor.api.allowFrom`

IP address ranges of clients allowed to make API requests.

**Type:** `list of string`

**Default:**

```nix
[
  "127.0.0.1"
  "::1"
]
```

**Example:**

```nix
[
  "0.0.0.0/0"
  "::/0"
]
```

**Declared in:** [nixos/modules/services/networking/pdns-recursor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/pdns-recursor.nix)

## `services.pdns-recursor.api.port`

Port number Recursor REST API server will bind to.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8082
```

**Declared in:** [nixos/modules/services/networking/pdns-recursor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/pdns-recursor.nix)

## `services.pdns-recursor.dns.address`

IP addresses Recursor DNS server will bind to.

**Type:** `string or list of string`

**Default:**

```nix
[
  "::"
  "0.0.0.0"
]
```

**Declared in:** [nixos/modules/services/networking/pdns-recursor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/pdns-recursor.nix)

## `services.pdns-recursor.dns.allowFrom`

IP address ranges of clients allowed to make DNS queries.

**Type:** `list of string`

**Default:**

```nix
[
  "127.0.0.0/8"
  "10.0.0.0/8"
  "100.64.0.0/10"
  "169.254.0.0/16"
  "192.168.0.0/16"
  "172.16.0.0/12"
  "::1/128"
  "fc00::/7"
  "fe80::/10"
]
```

**Example:**

```nix
[
  "0.0.0.0/0"
  "::/0"
]
```

**Declared in:** [nixos/modules/services/networking/pdns-recursor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/pdns-recursor.nix)

## `services.pdns-recursor.dns.port`

Port number Recursor DNS server will bind to.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
53
```

**Declared in:** [nixos/modules/services/networking/pdns-recursor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/pdns-recursor.nix)

## `services.pdns-recursor.dnssecValidation`

Controls the level of DNSSEC processing done by the PowerDNS Recursor. See <https://doc.powerdns.com/md/recursor/dnssec/> for a detailed explanation.

**Type:** `one of "off", "process-no-validate", "process", "log-fail", "validate"`

**Default:**

```nix
"validate"
```

**Declared in:** [nixos/modules/services/networking/pdns-recursor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/pdns-recursor.nix)

## `services.pdns-recursor.exportHosts`

Whether to export names and IP addresses defined in /etc/hosts.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/pdns-recursor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/pdns-recursor.nix)

## `services.pdns-recursor.forwardZones`

DNS zones to be forwarded to other authoritative servers.

**Type:** `attribute set`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/pdns-recursor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/pdns-recursor.nix)

## `services.pdns-recursor.forwardZonesRecurse`

DNS zones to be forwarded to other recursive servers.

**Type:** `attribute set`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  eth = "[::1]:5353";
}
```

**Declared in:** [nixos/modules/services/networking/pdns-recursor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/pdns-recursor.nix)

## `services.pdns-recursor.luaConfig`

The content Lua configuration file for PowerDNS Recursor. See <https://doc.powerdns.com/recursor/lua-config/index.html>.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/pdns-recursor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/pdns-recursor.nix)

## `services.pdns-recursor.resolveNamecoin`

Resolve `.bit` top-level domains using ncdns and namecoin.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/ncdns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ncdns.nix)

## `services.pdns-recursor.serveRFC1918`

Whether to directly resolve the RFC1918 reverse-mapping domains: `10.in-addr.arpa`, `168.192.in-addr.arpa`, `16-31.172.in-addr.arpa` This saves load on the AS112 servers.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/pdns-recursor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/pdns-recursor.nix)

## `services.pdns-recursor.settings`

PowerDNS Recursor settings. Use this option to configure Recursor settings not exposed in a NixOS option or to bypass one. See the full documentation at <https://doc.powerdns.com/recursor/yamlsettings.html> for the available options.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  loglevel = 8;
  log-common-errors = true;
}
```

**Declared in:** [nixos/modules/services/networking/pdns-recursor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/pdns-recursor.nix)
