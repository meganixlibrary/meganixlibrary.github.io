---
title: "services.dnscrypt-proxy"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.dnscrypt-proxy"
license: "MIT"
options: 5
---

# services.dnscrypt-proxy

## `services.dnscrypt-proxy.enable`

Whether to enable dnscrypt-proxy.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/dnscrypt-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/dnscrypt-proxy.nix)

## `services.dnscrypt-proxy.package`

The dnscrypt-proxy package to use.

**Type:** `package`

**Default:**

```nix
pkgs.dnscrypt-proxy
```

**Declared in:** [nixos/modules/services/networking/dnscrypt-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/dnscrypt-proxy.nix)

## `services.dnscrypt-proxy.configFile`

Path to TOML config file. See: <https://github.com/DNSCrypt/dnscrypt-proxy/blob/master/dnscrypt-proxy/example-dnscrypt-proxy.toml> If this option is set, it will override any configuration done in options.services.dnscrypt-proxy.settings.

**Type:** `absolute path`

**Default:**

TOML file generated from [`services.dnscrypt-proxy.settings`](#servicesdnscrypt-proxysettings)

**Example:**

```nix
"/etc/dnscrypt-proxy/dnscrypt-proxy.toml"
```

**Declared in:** [nixos/modules/services/networking/dnscrypt-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/dnscrypt-proxy.nix)

## `services.dnscrypt-proxy.settings`

Attrset that is converted and passed as TOML config file. For available params, see: <https://github.com/DNSCrypt/dnscrypt-proxy/blob/2.1.20/dnscrypt-proxy/example-dnscrypt-proxy.toml>

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  sources.public-resolvers = {
    urls = [ "https://download.dnscrypt.info/resolvers-list/v2/public-resolvers.md" ];
    cache_file = "public-resolvers.md";
    minisign_key = "RWQf6LRCGA9i53mlYecO4IzT51TGPpvWucNSCh1CBM0QTaLn73Y7GFO3";
    refresh_delay = 72;
  };
}
```

**Declared in:** [nixos/modules/services/networking/dnscrypt-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/dnscrypt-proxy.nix)

## `services.dnscrypt-proxy.upstreamDefaults`

Whether to base the config declared in [`services.dnscrypt-proxy.settings`](#servicesdnscrypt-proxysettings) on the upstream example config (<https://github.com/DNSCrypt/dnscrypt-proxy/blob/master/dnscrypt-proxy/example-dnscrypt-proxy.toml>)

Disable this if you want to declare your dnscrypt config from scratch.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/dnscrypt-proxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/dnscrypt-proxy.nix)
