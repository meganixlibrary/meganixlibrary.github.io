---
title: "services.zapret2"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.zapret2"
license: "MIT"
options: 21
---

# services.zapret2

## `services.zapret2.enable`

Whether to enable zapret2, an extensible DPI bypass program.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/zapret2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/zapret2.nix)

## `services.zapret2.package`

The zapret2 package to use.

**Type:** `package`

**Default:**

```nix
pkgs.zapret2
```

**Declared in:** [nixos/modules/services/networking/zapret2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/zapret2.nix)

## `services.zapret2.extraOptions`

Extra command line parameters to pass to Zapret2.

Profiles and desync strategies should not be set here, instead the [`services.zapret2.profiles`](#serviceszapret2profiles) option should be used instead, which allows profiles to be defined and merged correctly across multiple NixOS modules.

The `--lua-init` parameters should not be included here, the files to load should instead be set via the [`services.zapret2.files`](#serviceszapret2files) option.

Likewise, the `--qnum` and `--fwmark` parameters should also not be included, instead the queue number and firewall desync mark can be set using the [`services.zapret2.firewall.queue`](#serviceszapret2firewallqueue) and [`services.zapret2.firewall.desyncFwmark`](#serviceszapret2firewalldesyncfwmark) options respectively.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--debug"
]
```

**Declared in:** [nixos/modules/services/networking/zapret2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/zapret2.nix)

## `services.zapret2.files`

List of Lua files that will be loaded and executed once on startup. Each entry in the list can be either an absolute path (including the .lua extension) or the name of a standard library file bundled with zapret2 (without the .lua extension). In case of the latter, they will be automatically resolved to the files in the configured zapret2 package.

**Type:** `list of (non-empty string or absolute path)`

**Default:**

```nix
[
  "zapret-lib"
  "zapret-antidpi"
]
```

**Example:**

```nix
[
  "zapret-lib"
  "zapret-obfs"
  "/path/to/custom.lua"
]
```

**Declared in:** [nixos/modules/services/networking/zapret2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/zapret2.nix)

## `services.zapret2.firewall.configureAutomatically`

Whether to automatically configure the firewall rules to apply the DPI bypass to all outgoing non-local connections (using nftables).

If disabled, the only options that will be used are `firewall.queue` and `firewall.desyncFwmark`, for the `--qnum` and `--fwmark` parameters respectively.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/zapret2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/zapret2.nix)

## `services.zapret2.firewall.desyncFwmark`

The desync mark bitmask to use. This bitmask must contain only a single bit, and must be unique among all other nftables rules.

**Type:** `string matching the pattern 0x(1|2|4|8)(0){0,7}`

**Default:**

```nix
"0x40000000"
```

**Example:**

```nix
"0x10000000"
```

**Declared in:** [nixos/modules/services/networking/zapret2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/zapret2.nix)

## `services.zapret2.firewall.interfaces`

A filter for which interfaces to apply the DPI bypass to. Setting this option to null (the default) means the DPI bypass applies to all interfaces.

**Type:** `null or (non-empty (list of non-empty string))`

**Default:**

```nix
null
```

**Example:**

```nix
[
  "eth0"
]
```

**Declared in:** [nixos/modules/services/networking/zapret2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/zapret2.nix)

## `services.zapret2.firewall.maxPackets`

The number of packets in each connection to route via Zapret2. For example, a value of 16 will only subject the first 16 packets in each connection to anti-DPI measures. It's recommended to keep this value low in order to avoid routing unnecessary traffic through userspace if possible. However, if necessary, all traffic can be routed by setting this option to null.

**Type:** `null or integer between 2 and 65535 (both inclusive)`

**Default:**

```nix
16
```

**Example:**

```nix
20
```

**Declared in:** [nixos/modules/services/networking/zapret2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/zapret2.nix)

## `services.zapret2.firewall.queue`

The nfqueue queue number to use. This number must be unique between all other programs using nfqueue.

**Type:** `integer between 0 and 65535 (both inclusive)`

**Default:**

```nix
200
```

**Example:**

```nix
400
```

**Declared in:** [nixos/modules/services/networking/zapret2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/zapret2.nix)

## `services.zapret2.firewall.tcpPorts`

A list of destination TCP ports that are routed to Zapret2 at the firewall level. Setting this option to null (the default) means all TCP connections are routed to Zapret2. Setting this option to an empty list disables routing to Zapret2 for any TCP connection.

**Type:** `null or (list of 16 bit unsigned integer; between 0 and 65535 (both inclusive))`

**Default:**

```nix
null
```

**Example:**

```nix
[
  80
  443
]
```

**Declared in:** [nixos/modules/services/networking/zapret2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/zapret2.nix)

## `services.zapret2.firewall.udpPorts`

A list of destination UDP ports that are routed to Zapret2 at the firewall level. Setting this option to null (the default) means all UDP connections are routed to Zapret2. Setting this option to an empty list disables routing to Zapret2 for any UDP connection.

**Type:** `null or (list of 16 bit unsigned integer; between 0 and 65535 (both inclusive))`

**Default:**

```nix
null
```

**Example:**

```nix
[
  443
]
```

**Declared in:** [nixos/modules/services/networking/zapret2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/zapret2.nix)

## `services.zapret2.profiles`

Defines DPI bypass profiles for Zapret2.

Note that each profile should have a unique `--filter-*` option. By default, a profile matches all traffic, and when a profile matches some traffic, no other profile is evaluated. Since profiles are matched in order they are passed on the command line, the ordering of profiles is important, and if a "fallback"/catch-all profile is defined, it should be defined with a high priority to make sure it is last in the list of profiles.

Each profile will be prepended with the `--name` option to set the name, and then joined together with `--new` between profiles to form the final command-line parameters that will be passed to Zapret2. Therefore, neither `--name` nor `--new` should be used in the values.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  https = {
    parameters = [
      "--filter-tcp=443"
      "--payload=tls_client_hello"
      "--lua-desync=fake:blob=fake_default_tls:tcp_ts=-1000:repeats=1"
      "--lua-desync=fakedsplit:pos=1,midsld:tcp_ts=-1000"
    ];
  };
}
```

**Declared in:** [nixos/modules/services/networking/zapret2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/zapret2.nix)

## `services.zapret2.profiles.<name>.hosts.autodetect.enable`

Whether to enable automatic tracking of which hosts the DPI bypass is necessary for .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/zapret2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/zapret2.nix)

## `services.zapret2.profiles.<name>.hosts.autodetect.file`

The file where the automatic host list is saved. This path must be writable by the user Zapret2 runs as (by default, it uses a dynamic user, so it should generally be in `/var/lib/zapret2`).

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/zapret2/‹name›-hosts.txt"
```

**Declared in:** [nixos/modules/services/networking/zapret2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/zapret2.nix)

## `services.zapret2.profiles.<name>.hosts.exclude`

An explicit list of hostnames to exclude from the DPI bypass. Each member is a hostname, optionally prefixed with ^ to be a strict match (by default all subdomains are matched).

If set to null (the default) or an empty list, no exclude list is set, meaning no hostnames are excluded from the DPI bypass.

**Type:** `null or (list of non-empty string)`

**Default:**

```nix
null
```

**Example:**

```nix
[
  "ru"
  "yandex.net"
  "yastatic.net"
]
```

**Declared in:** [nixos/modules/services/networking/zapret2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/zapret2.nix)

## `services.zapret2.profiles.<name>.hosts.include`

An explicit list of hostnames to include in the DPI bypass. Each member is a hostname, optionally prefixed with ^ to be a strict match (by default all subdomains are matched).

If set to null (the default), no include list is set, meaning all hostnames are included in the DPI bypass. If set to an empty list, the include list will be empty, and no hostname will be included in the DPI bypass.

**Type:** `null or (list of non-empty string)`

**Default:**

```nix
null
```

**Example:**

```nix
[
  "youtube.com"
  "chess.com"
]
```

**Declared in:** [nixos/modules/services/networking/zapret2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/zapret2.nix)

## `services.zapret2.profiles.<name>.ips.exclude`

An explicit list of IP addresses to exclude from the DPI bypass. Each member is an IPv4 or IPv6 address, or a subnet in CIDR notation.

If set to null (the default) or an empty list, no exclude list is set, meaning no IP addresses are excluded from the DPI bypass.

**Type:** `null or (list of non-empty string)`

**Default:**

```nix
null
```

**Example:**

```nix
[
  "173.245.48.0/20"
  "103.21.244.0/22"
  "103.22.200.0/22"
  "103.31.4.0/22"
  "141.101.64.0/18"
  "108.162.192.0/18"
  "190.93.240.0/20"
  "188.114.96.0/20"
  "197.234.240.0/22"
  "198.41.128.0/17"
  "162.158.0.0/15"
  "104.16.0.0/13"
  "104.24.0.0/14"
  "172.64.0.0/13"
  "131.0.72.0/22"
]
```

**Declared in:** [nixos/modules/services/networking/zapret2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/zapret2.nix)

## `services.zapret2.profiles.<name>.ips.include`

An explicit list of IP addresses to include in the DPI bypass. Each member is an IPv4 or IPv6 address, or a subnet in CIDR notation.

If set to null (the default), no include list is set, meaning all IP addresses are included in the DPI bypass. If set to an empty list, the include list will be empty, and no IP address will be included in the DPI bypass.

**Type:** `null or (list of non-empty string)`

**Default:**

```nix
null
```

**Example:**

```nix
[
  "213.59.192.0/18"
]
```

**Declared in:** [nixos/modules/services/networking/zapret2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/zapret2.nix)

## `services.zapret2.profiles.<name>.name`

A unique string that identifies this profile.

**Type:** `non-empty string`

**Default:**

```nix
"‹name›"
```

**Declared in:** [nixos/modules/services/networking/zapret2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/zapret2.nix)

## `services.zapret2.profiles.<name>.parameters`

The parameters to use for this profile. Note that, when using multiple profiles, a `--filter-*` parameter MUST be defined, otherwise the first profile will match everything and no other profile will even be executed.

To obtain a list of suitable parameters, consider running the `blockcheck2` program (part of the zapret2 package), searching the [Zapret forums](https://ntc.party/c/community-software/zapret-antidpi/) for community solutions, or consulting the [Zapret manual](https://github.com/bol-van/zapret2/blob/master/docs/manual.en.md).

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--filter-tcp=443"
  "--payload=tls_client_hello"
  "--lua-desync=fake:blob=fake_default_tls:tcp_ts=-1000:repeats=1"
  "--lua-desync=fakedsplit:pos=1,midsld:tcp_ts=-1000"
]
```

**Declared in:** [nixos/modules/services/networking/zapret2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/zapret2.nix)

## `services.zapret2.profiles.<name>.priority`

The priority for the profile when constructing the command-line parameters. Lower priority values will cause the profile to be ordered before others, meaning it will be matched before others. Higher priority values will cause the profile to be ordered after others, meaning it will be matched after others.

**Type:** `signed integer`

**Default:**

```nix
1000
```

**Example:**

```nix
0
```

**Declared in:** [nixos/modules/services/networking/zapret2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/zapret2.nix)
