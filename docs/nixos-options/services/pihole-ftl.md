---
title: "services.pihole-ftl"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.pihole-ftl"
license: "MIT"
options: 22
---

# services.pihole-ftl

## `services.pihole-ftl.enable`

Whether to enable Pi-hole FTL.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/pihole-ftl.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/pihole-ftl.nix)

## `services.pihole-ftl.package`

The pihole-ftl package to use.

**Type:** `package`

**Default:**

```nix
pkgs.pihole-ftl
```

**Declared in:** [nixos/modules/services/networking/pihole-ftl.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/pihole-ftl.nix)

## `services.pihole-ftl.group`

Group to run the service as.

**Type:** `string`

**Default:**

```nix
"pihole"
```

**Declared in:** [nixos/modules/services/networking/pihole-ftl.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/pihole-ftl.nix)

## `services.pihole-ftl.lists`

Deny (or allow) domain lists to use

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    url = "https://raw.githubusercontent.com/StevenBlack/hosts/master/hosts";
  }
]
```

**Declared in:** [nixos/modules/services/networking/pihole-ftl.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/pihole-ftl.nix)

## `services.pihole-ftl.lists.*.enabled`

Whether this list is enabled

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/pihole-ftl.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/pihole-ftl.nix)

## `services.pihole-ftl.lists.*.description`

Description of the list

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/pihole-ftl.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/pihole-ftl.nix)

## `services.pihole-ftl.lists.*.type`

Whether domains on this list should be explicitly allowed, or blocked

**Type:** `one of "allow", "block"`

**Default:**

```nix
"block"
```

**Declared in:** [nixos/modules/services/networking/pihole-ftl.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/pihole-ftl.nix)

## `services.pihole-ftl.lists.*.url`

URL of the domain list

**Type:** `string`

**Declared in:** [nixos/modules/services/networking/pihole-ftl.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/pihole-ftl.nix)

## `services.pihole-ftl.logDirectory`

Path for Pi-hole log files

**Type:** `absolute path`

**Default:**

```nix
"/var/log/pihole"
```

**Declared in:** [nixos/modules/services/networking/pihole-ftl.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/pihole-ftl.nix)

## `services.pihole-ftl.macvendorURL`

URL from which to download the macvendor.db file.

**Type:** `string`

**Default:**

```nix
"https://ftl.pi-hole.net/macvendor.db"
```

**Declared in:** [nixos/modules/services/networking/pihole-ftl.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/pihole-ftl.nix)

## `services.pihole-ftl.openFirewallDHCP`

Open ports in the firewall for pihole-FTL's DHCP server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/pihole-ftl.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/pihole-ftl.nix)

## `services.pihole-ftl.openFirewallDNS`

Open ports in the firewall for pihole-FTL's DNS server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/pihole-ftl.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/pihole-ftl.nix)

## `services.pihole-ftl.openFirewallWebserver`

Open ports in the firewall for pihole-FTL's webserver, as configured in `settings.webserver.port`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/pihole-ftl.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/pihole-ftl.nix)

## `services.pihole-ftl.piholePackage`

The pihole package to use.

**Type:** `package`

**Default:**

```nix
pkgs.pihole
```

**Declared in:** [nixos/modules/services/networking/pihole-ftl.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/pihole-ftl.nix)

## `services.pihole-ftl.privacyLevel`

Level of detail in generated statistics. 0 enables full statistics, 3 shows only anonymous statistics.

See [the documentation](https://docs.pi-hole.net/ftldns/privacylevels).

Also see services.dnsmasq.settings.log-queries to completely disable query logging.

**Type:** `integer or floating point number between 0 and 3 (both inclusive)`

**Default:**

```nix
0
```

**Example:**

```nix
3
```

**Declared in:** [nixos/modules/services/networking/pihole-ftl.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/pihole-ftl.nix)

## `services.pihole-ftl.queryLogDeleter.enable`

Whether to enable Pi-hole FTL DNS query log deleter.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/pihole-ftl.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/pihole-ftl.nix)

## `services.pihole-ftl.queryLogDeleter.age`

Delete DNS query logs older than this many days, if [`services.pihole-ftl.queryLogDeleter.enable`](#servicespihole-ftlquerylogdeleterenable) is on.

**Type:** `signed integer`

**Default:**

```nix
90
```

**Declared in:** [nixos/modules/services/networking/pihole-ftl.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/pihole-ftl.nix)

## `services.pihole-ftl.queryLogDeleter.interval`

How often the query log deleter is run. See systemd.time(7) for more information about the format.

**Type:** `string`

**Default:**

```nix
"weekly"
```

**Declared in:** [nixos/modules/services/networking/pihole-ftl.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/pihole-ftl.nix)

## `services.pihole-ftl.settings`

Configuration options for pihole.toml. See the upstream [documentation](https://docs.pi-hole.net/ftldns/configfile).

**Type:** `TOML value`

**Declared in:** [nixos/modules/services/networking/pihole-ftl.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/pihole-ftl.nix)

## `services.pihole-ftl.stateDirectory`

Path for pihole state files.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/pihole"
```

**Declared in:** [nixos/modules/services/networking/pihole-ftl.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/pihole-ftl.nix)

## `services.pihole-ftl.useDnsmasqConfig`

Import options defined in [`services.dnsmasq.settings`](dnsmasq.md#servicesdnsmasqsettings) via misc.dnsmasq_lines in Pi-hole's config.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/pihole-ftl.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/pihole-ftl.nix)

## `services.pihole-ftl.user`

User to run the service as.

**Type:** `string`

**Default:**

```nix
"pihole"
```

**Declared in:** [nixos/modules/services/networking/pihole-ftl.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/pihole-ftl.nix)
