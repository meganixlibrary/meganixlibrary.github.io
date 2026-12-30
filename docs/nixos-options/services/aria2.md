---
title: "services.aria2"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.aria2"
license: "MIT"
options: 12
---

# services.aria2

## `services.aria2.enable`

Whether or not to enable the headless Aria2 daemon service.

Aria2 daemon can be controlled via the RPC interface using one of many WebUIs (http://localhost:6800/ by default).

Targets are downloaded to `/var/lib/aria2/Downloads` by default and are accessible to users in the `aria2` group.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/aria2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/aria2.nix)

## `services.aria2.downloadDirPermission`

The permission for `settings.dir`.

The default is 0770, which denies access for users not in the `aria2` group.

You may want to adjust `serviceUMask` as well, which further restricts the file permission for newly created files (i.e. the downloads).

**Type:** `string`

**Default:**

```nix
"0770"
```

**Declared in:** [nixos/modules/services/networking/aria2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/aria2.nix)

## `services.aria2.openPorts`

Open listen and RPC ports found in `settings.listen-port` and `settings.rpc-listen-port` options in the firewall.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/aria2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/aria2.nix)

## `services.aria2.rpcSecretFile`

A file containing the RPC secret authorization token. Read <https://aria2.github.io/manual/en/html/aria2c.html#rpc-auth> to know how this option value is used.

**Type:** `absolute path`

**Example:**

```nix
"/run/secrets/aria2-rpc-token.txt"
```

**Declared in:** [nixos/modules/services/networking/aria2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/aria2.nix)

## `services.aria2.serviceUMask`

The file mode creation mask for Aria2 service.

The default is 0022 for compatibility reason, as this is the default used by systemd. However, this results in file permission 0644 for new files, and denies `aria2` group member from modifying the file.

You may want to set this value to `0002` so you can manage the file more easily.

**Type:** `string`

**Default:**

```nix
"0022"
```

**Example:**

```nix
"0002"
```

**Declared in:** [nixos/modules/services/networking/aria2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/aria2.nix)

## `services.aria2.settings`

Generates the `aria2.conf` file. Refer to [the documentation](https://aria2.github.io/manual/en/html/aria2c.html#synopsis) for all possible settings.

**Type:** `open submodule of attribute set of (boolean or signed integer or floating point number or (optionally newline-terminated) single-line string)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/aria2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/aria2.nix)

## `services.aria2.settings.enable-rpc`

Enable JSON-RPC/XML-RPC server.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/aria2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/aria2.nix)

## `services.aria2.settings.conf-path`

Configuration file path.

**Type:** `(optionally newline-terminated) single-line string`

**Default:**

```nix
"/var/lib/aria2/aria2.conf"
```

**Declared in:** [nixos/modules/services/networking/aria2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/aria2.nix)

## `services.aria2.settings.dir`

Directory to store downloaded files.

**Type:** `(optionally newline-terminated) single-line string`

**Default:**

```nix
"/var/lib/aria2/Downloads"
```

**Declared in:** [nixos/modules/services/networking/aria2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/aria2.nix)

## `services.aria2.settings.listen-port`

Set UDP listening port range used by DHT(IPv4, IPv6) and UDP tracker.

**Type:** `list of attribute set of 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
[
  {
    from = 6881;
    to = 6999;
  }
]
```

**Declared in:** [nixos/modules/services/networking/aria2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/aria2.nix)

## `services.aria2.settings.rpc-listen-port`

Specify a port number for JSON-RPC/XML-RPC server to listen to. Possible Values: 1024-65535

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
6800
```

**Declared in:** [nixos/modules/services/networking/aria2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/aria2.nix)

## `services.aria2.settings.save-session`

Save error/unfinished downloads to FILE on exit.

**Type:** `(optionally newline-terminated) single-line string`

**Default:**

```nix
"/var/lib/aria2/aria2.session"
```

**Declared in:** [nixos/modules/services/networking/aria2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/aria2.nix)
