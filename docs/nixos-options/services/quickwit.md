---
title: "services.quickwit"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.quickwit"
license: "MIT"
options: 13
---

# services.quickwit

## `services.quickwit.enable`

Whether to enable Quickwit.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/search/quickwit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/quickwit.nix)

## `services.quickwit.package`

The Quickwit package to use.

**Type:** `package`

**Default:**

```nix
pkgs.quickwit
```

**Declared in:** [nixos/modules/services/search/quickwit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/quickwit.nix)

## `services.quickwit.dataDir`

Data directory for Quickwit. If you change this, you need to manually create the directory. You also need to create the `quickwit` user and group, or change [`services.quickwit.user`](#servicesquickwituser) and [`services.quickwit.group`](#servicesquickwitgroup) to existing ones with access to the directory.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/quickwit"
```

**Declared in:** [nixos/modules/services/search/quickwit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/quickwit.nix)

## `services.quickwit.extraFlags`

Extra command line options to pass to Quickwit.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/search/quickwit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/quickwit.nix)

## `services.quickwit.group`

The group quickwit runs as. Should be left at default unless you have very specific needs.

**Type:** `string`

**Default:**

```nix
"quickwit"
```

**Declared in:** [nixos/modules/services/search/quickwit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/quickwit.nix)

## `services.quickwit.restartIfChanged`

Automatically restart the service on config change. This can be set to false to defer restarts on a server or cluster. Please consider the security implications of inadvertently running an older version, and the possibility of unexpected behavior caused by inconsistent versions across a cluster when disabling this option.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/search/quickwit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/quickwit.nix)

## `services.quickwit.settings`

Quickwit configuration.

**Type:** `open submodule of (YAML 1.1 value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/search/quickwit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/quickwit.nix)

## `services.quickwit.settings.grpc_listen_port`

The port to listen on for gRPC traffic.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
7281
```

**Declared in:** [nixos/modules/services/search/quickwit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/quickwit.nix)

## `services.quickwit.settings.listen_address`

Listen address of Quickwit.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/search/quickwit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/quickwit.nix)

## `services.quickwit.settings.rest`

Rest server configuration for Quickwit

**Type:** `open submodule of (YAML 1.1 value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/search/quickwit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/quickwit.nix)

## `services.quickwit.settings.rest.listen_port`

The port to listen on for HTTP REST traffic.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
7280
```

**Declared in:** [nixos/modules/services/search/quickwit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/quickwit.nix)

## `services.quickwit.settings.version`

Configuration file version.

**Type:** `floating point number`

**Default:**

```nix
0.7
```

**Declared in:** [nixos/modules/services/search/quickwit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/quickwit.nix)

## `services.quickwit.user`

The user Quickwit runs as. Should be left at default unless you have very specific needs.

**Type:** `string`

**Default:**

```nix
"quickwit"
```

**Declared in:** [nixos/modules/services/search/quickwit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/quickwit.nix)
