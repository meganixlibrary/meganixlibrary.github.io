---
title: "services.smartdns"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.smartdns"
license: "MIT"
options: 3
---

# services.smartdns

## `services.smartdns.enable`

Whether to enable SmartDNS DNS server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/smartdns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/smartdns.nix)

## `services.smartdns.bindPort`

DNS listening port number.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
53
```

**Declared in:** [nixos/modules/services/networking/smartdns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/smartdns.nix)

## `services.smartdns.settings`

A set that will be generated into configuration file, see the [SmartDNS README](https://github.com/pymumu/smartdns/blob/master/ReadMe_en.md#configuration-parameter) for details of configuration parameters. You could override the options here like [`services.smartdns.bindPort`](#servicessmartdnsbindport) by writing `settings.bind = ":5353 -no-rule -group example";`.

**Type:** `attribute set of ((list of (string or signed integer or boolean)) or (string or signed integer or boolean) convertible to it)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  bind = ":5353 -no-rule -group example";
  cache-size = 4096;
  server-tls = [ "8.8.8.8:853" "1.1.1.1:853" ];
  server-https = "https://cloudflare-dns.com/dns-query -exclude-default-group";
  prefetch-domain = true;
  speed-check-mode = "ping,tcp:80";
};
```

**Declared in:** [nixos/modules/services/networking/smartdns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/smartdns.nix)
