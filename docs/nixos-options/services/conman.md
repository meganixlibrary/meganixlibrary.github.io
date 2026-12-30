---
title: "services.conman"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.conman"
license: "MIT"
options: 4
---

# services.conman

## `services.conman.enable`

Whether to enable Enable the conman Console manager.

Either `configFile` or `config` must be specified. .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/conman.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/conman.nix)

## `services.conman.package`

The conman package to use.

**Type:** `package`

**Default:**

```nix
pkgs.conman
```

**Declared in:** [nixos/modules/services/misc/conman.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/conman.nix)

## `services.conman.config`

The configuration object.

Either `configFile` or `config` must be specified.

See <https://github.com/dun/conman/wiki/Man-5-conman.conf#files>.

**Type:** `null or strings concatenated with "\n"`

**Default:**

```nix
null
```

**Example:**

```nix
''
  server coredump=off
  server keepalive=on
  server loopback=off
  server timestamp=1h
  
  # global config
  global log="/var/log/conman/%N.log"
  global seropts="9600,8n1"
  global ipmiopts="U:<user>,P:<password>"
''
```

**Declared in:** [nixos/modules/services/misc/conman.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/conman.nix)

## `services.conman.configFile`

The absolute path to the configuration file.

Either `configFile` or `config` must be specified.

See <https://github.com/dun/conman/wiki/Man-5-conman.conf#files>.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/conman.conf"
```

**Declared in:** [nixos/modules/services/misc/conman.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/conman.nix)
