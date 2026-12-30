---
title: "services.lokinet"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.lokinet"
license: "MIT"
options: 9
---

# services.lokinet

## `services.lokinet.enable`

Whether to enable Lokinet daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/lokinet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/lokinet.nix)

## `services.lokinet.package`

The lokinet package to use.

**Type:** `package`

**Default:**

```nix
pkgs.lokinet
```

**Declared in:** [nixos/modules/services/networking/lokinet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/lokinet.nix)

## `services.lokinet.settings`

Configuration for Lokinet. Currently, the best way to view the available settings is by generating a config file using `lokinet -g`.

**Type:** `open submodule of attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string) or a list of them for duplicate keys)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  dns = {
    bind = "127.3.2.1";
    upstream = [ "1.1.1.1" "8.8.8.8" ];
  };

  network.exit-node = [ "example.loki" "example2.loki" ];
}
```

**Declared in:** [nixos/modules/services/networking/lokinet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/lokinet.nix)

## `services.lokinet.settings.dns.bind`

Address to bind to for handling DNS requests.

**Type:** `string`

**Default:**

```nix
"127.3.2.1"
```

**Declared in:** [nixos/modules/services/networking/lokinet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/lokinet.nix)

## `services.lokinet.settings.dns.upstream`

Upstream resolver(s) to use as fallback for non-loki addresses. Multiple values accepted.

**Type:** `list of string`

**Default:**

```nix
[
  "9.9.9.10"
]
```

**Example:**

```nix
[
  "1.1.1.1"
  "8.8.8.8"
]
```

**Declared in:** [nixos/modules/services/networking/lokinet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/lokinet.nix)

## `services.lokinet.settings.network.exit`

Whether to act as an exit node. Beware that this increases demand on the server and may pose liability concerns. Enable at your own risk.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/lokinet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/lokinet.nix)

## `services.lokinet.settings.network.exit-node`

Specify a `.loki` address and an optional ip range to use as an exit broker. See <http://probably.loki/wiki/index.php?title=Exit_Nodes> for a list of exit nodes.

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Example:**

```nix
''
  exit-node = [ "example.loki" ];              # maps all exit traffic to example.loki
  exit-node = [ "example.loki:100.0.0.0/24" ]; # maps 100.0.0.0/24 to example.loki
''
```

**Declared in:** [nixos/modules/services/networking/lokinet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/lokinet.nix)

## `services.lokinet.settings.network.keyfile`

The private key to persist address with. If not specified the address will be ephemeral. This keyfile is generated automatically if the specified file doesn't exist.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"snappkey.private"
```

**Declared in:** [nixos/modules/services/networking/lokinet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/lokinet.nix)

## `services.lokinet.useLocally`

Whether to use Lokinet locally.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/lokinet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/lokinet.nix)
