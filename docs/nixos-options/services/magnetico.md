---
title: "services.magnetico"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.magnetico"
license: "MIT"
options: 11
---

# services.magnetico

## `services.magnetico.enable`

Whether to enable Magnetico, Bittorrent DHT crawler.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/torrent/magnetico.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/magnetico.nix)

## `services.magnetico.crawler.address`

Address to be used for indexing DHT nodes.

**Type:** `string`

**Default:**

```nix
"0.0.0.0"
```

**Example:**

```nix
"1.2.3.4"
```

**Declared in:** [nixos/modules/services/torrent/magnetico.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/magnetico.nix)

## `services.magnetico.crawler.extraOptions`

Extra command line arguments to pass to magneticod.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/torrent/magnetico.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/magnetico.nix)

## `services.magnetico.crawler.maxLeeches`

Maximum number of simultaneous leeches.

**Type:** `positive integer, meaning >0`

**Default:**

```nix
200
```

**Declared in:** [nixos/modules/services/torrent/magnetico.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/magnetico.nix)

## `services.magnetico.crawler.maxNeighbors`

Maximum number of simultaneous neighbors of an indexer. Be careful changing this number: high values can very easily cause your network to be congested or even crash your router.

**Type:** `positive integer, meaning >0`

**Default:**

```nix
1000
```

**Declared in:** [nixos/modules/services/torrent/magnetico.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/magnetico.nix)

## `services.magnetico.crawler.port`

Port to be used for indexing DHT nodes. This port should be added to [`networking.firewall.allowedTCPPorts`](../networking/firewall.md#networkingfirewallallowedtcpports).

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
0
```

**Declared in:** [nixos/modules/services/torrent/magnetico.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/magnetico.nix)

## `services.magnetico.web.address`

Address the web interface will listen to.

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Example:**

```nix
"1.2.3.4"
```

**Declared in:** [nixos/modules/services/torrent/magnetico.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/magnetico.nix)

## `services.magnetico.web.credentials`

The credentials to access the web interface, in case authentication is enabled, in the format `username:hash`. If unset no authentication will be required.

Usernames must start with a lowercase (\[a-z\]) ASCII character, might contain non-consecutive underscores except at the end, and consists of small-case a-z characters and digits 0-9. The `htpasswd` tool from the `apacheHttpd` package may be used to generate the hash: `htpasswd -bnBC 12 username password`

> **Warning:** The hashes will be stored world-readable in the nix store. Consider using the `credentialsFile` option if you don't want this.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  myuser = "$2y$12$YE01LZ8jrbQbx6c0s2hdZO71dSjn2p/O9XsYJpz.5968yCysUgiaG";
}
```

**Declared in:** [nixos/modules/services/torrent/magnetico.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/magnetico.nix)

## `services.magnetico.web.credentialsFile`

The path to the file holding the credentials to access the web interface. If unset no authentication will be required.

The file must contain user names and password hashes in the format `username:hash`, one for each line. Usernames must start with a lowecase (\[a-z\]) ASCII character, might contain non-consecutive underscores except at the end, and consists of small-case a-z characters and digits 0-9. The `htpasswd` tool from the `apacheHttpd` package may be used to generate the hash: `htpasswd -bnBC 12 username password`

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/torrent/magnetico.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/magnetico.nix)

## `services.magnetico.web.extraOptions`

Extra command line arguments to pass to magneticow.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/torrent/magnetico.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/magnetico.nix)

## `services.magnetico.web.port`

Port the web interface will listen to.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8080
```

**Declared in:** [nixos/modules/services/torrent/magnetico.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/magnetico.nix)
