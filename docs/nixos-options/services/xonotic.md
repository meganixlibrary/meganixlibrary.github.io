---
title: "services.xonotic"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.xonotic"
license: "MIT"
options: 14
---

# services.xonotic

## `services.xonotic.enable`

Whether to enable Xonotic dedicated server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/games/xonotic.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/xonotic.nix)

## `services.xonotic.package`

The xonotic-dedicated package to use.

**Type:** `package`

**Default:**

```nix
pkgs.xonotic-dedicated
```

**Declared in:** [nixos/modules/services/games/xonotic.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/xonotic.nix)

## `services.xonotic.appendConfig`

Literal text to insert at the end of `server.cfg`.

**Type:** `null or strings concatenated with "\n"`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/games/xonotic.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/xonotic.nix)

## `services.xonotic.dataDir`

Data directory.

**Type:** `absolute path` (read only)

**Default:**

```nix
"/var/lib/xonotic"
```

**Declared in:** [nixos/modules/services/games/xonotic.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/xonotic.nix)

## `services.xonotic.openFirewall`

Open the firewall for TCP and UDP on the specified port.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/games/xonotic.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/xonotic.nix)

## `services.xonotic.prependConfig`

Literal text to insert at the start of `server.cfg`.

**Type:** `null or strings concatenated with "\n"`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/games/xonotic.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/xonotic.nix)

## `services.xonotic.settings`

Generates the `server.cfg` file. Refer to [upstream's example](https://gitlab.com/xonotic/xonotic/-/blob/master/server/server.cfg) for details.

**Type:** `open submodule of attribute set of ((optionally newline-terminated) single-line string or signed integer or floating point number or non-empty (list of ((optionally newline-terminated) single-line string or signed integer or floating point number)))`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/games/xonotic.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/xonotic.nix)

## `services.xonotic.settings.hostname`

The name that will appear in the server list. `$g_xonoticversion` gets replaced with the current version.

**Type:** `(optionally newline-terminated) single-line string`

**Default:**

```nix
"Xonotic $g_xonoticversion Server"
```

**Declared in:** [nixos/modules/services/games/xonotic.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/xonotic.nix)

## `services.xonotic.settings.maxplayers`

Number of player slots on the server, including spectators.

**Type:** `signed integer`

**Default:**

```nix
16
```

**Declared in:** [nixos/modules/services/games/xonotic.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/xonotic.nix)

## `services.xonotic.settings.net_address`

The address Xonotic will listen on.

**Type:** `(optionally newline-terminated) single-line string`

**Default:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/games/xonotic.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/xonotic.nix)

## `services.xonotic.settings.port`

The port Xonotic will listen on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
26000
```

**Declared in:** [nixos/modules/services/games/xonotic.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/xonotic.nix)

## `services.xonotic.settings.sv_motd`

Text displayed when players join the server.

**Type:** `(optionally newline-terminated) single-line string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/games/xonotic.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/xonotic.nix)

## `services.xonotic.settings.sv_public`

Controls whether the server will be publicly listed.

**Type:** `signed integer`

**Default:**

```nix
0
```

**Example:**

```nix
[
  -1
  1
]
```

**Declared in:** [nixos/modules/services/games/xonotic.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/xonotic.nix)

## `services.xonotic.settings.sv_termsofservice_url`

URL for the Terms of Service for playing on your server.

**Type:** `(optionally newline-terminated) single-line string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/games/xonotic.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/xonotic.nix)
