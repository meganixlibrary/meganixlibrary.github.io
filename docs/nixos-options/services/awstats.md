---
title: "services.awstats"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.awstats"
license: "MIT"
options: 13
---

# services.awstats

## `services.awstats.enable`

Whether to enable awstats, a real-time logfile analyzer.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/logging/awstats.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/awstats.nix)

## `services.awstats.configs`

Attribute set of domains to collect stats for.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "mysite" = {
    domain = "example.com";
    logFile = "/var/log/nginx/access.log";
  };
}
```

**Declared in:** [nixos/modules/services/logging/awstats.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/awstats.nix)

## `services.awstats.configs.<name>.domain`

The domain name to collect stats for.

**Type:** `string`

**Default:**

```nix
"‹name›"
```

**Example:**

```nix
"example.com"
```

**Declared in:** [nixos/modules/services/logging/awstats.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/awstats.nix)

## `services.awstats.configs.<name>.extraConfig`

Extra configuration to be appended to awstats.\${name}.conf.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "ValidHTTPCodes" = "404";
}
```

**Declared in:** [nixos/modules/services/logging/awstats.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/awstats.nix)

## `services.awstats.configs.<name>.hostAliases`

List of aliases the site has.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "www.example.org"
]
```

**Declared in:** [nixos/modules/services/logging/awstats.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/awstats.nix)

## `services.awstats.configs.<name>.logFile`

The log file to be scanned.

For mail, set this to

```
journalctl $OLD_CURSOR -u postfix.service | ${pkgs.perl}/bin/perl ${pkgs.awstats.out}/share/awstats/tools/maillogconvert.pl standard |
```

**Type:** `string`

**Example:**

```nix
"/var/log/nginx/access.log"
```

**Declared in:** [nixos/modules/services/logging/awstats.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/awstats.nix)

## `services.awstats.configs.<name>.logFormat`

The log format being used.

For mail, set this to

```
%time2 %email %email_r %host %host_r %method %url %code %bytesd
```

**Type:** `string`

**Default:**

```nix
"1"
```

**Declared in:** [nixos/modules/services/logging/awstats.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/awstats.nix)

## `services.awstats.configs.<name>.type`

The type of log being collected.

**Type:** `one of "mail", "web"`

**Default:**

```nix
"web"
```

**Example:**

```nix
"mail"
```

**Declared in:** [nixos/modules/services/logging/awstats.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/awstats.nix)

## `services.awstats.configs.<name>.webService.enable`

Whether to enable awstats web service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/logging/awstats.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/awstats.nix)

## `services.awstats.configs.<name>.webService.hostname`

The hostname the web service appears under.

**Type:** `string`

**Default:**

```nix
"‹name›"
```

**Declared in:** [nixos/modules/services/logging/awstats.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/awstats.nix)

## `services.awstats.configs.<name>.webService.urlPrefix`

The URL prefix under which the awstats pages appear.

**Type:** `string`

**Default:**

```nix
"/awstats"
```

**Declared in:** [nixos/modules/services/logging/awstats.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/awstats.nix)

## `services.awstats.dataDir`

The directory where awstats data will be stored.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/awstats"
```

**Declared in:** [nixos/modules/services/logging/awstats.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/awstats.nix)

## `services.awstats.updateAt`

Specification of the time at which awstats will get updated. (in the format described by [`systemd.time(7)`](https://www.freedesktop.org/software/systemd/man/systemd.time.html))

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"hourly"
```

**Declared in:** [nixos/modules/services/logging/awstats.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/awstats.nix)
