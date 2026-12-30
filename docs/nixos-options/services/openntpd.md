---
title: "services.openntpd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.openntpd"
license: "MIT"
options: 4
---

# services.openntpd

## `services.openntpd.enable`

Whether to enable OpenNTP time synchronization server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/ntp/openntpd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ntp/openntpd.nix)

## `services.openntpd.extraConfig`

Additional text appended to `openntpd.conf`.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  listen on 127.0.0.1
  listen on ::1
''
```

**Declared in:** [nixos/modules/services/networking/ntp/openntpd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ntp/openntpd.nix)

## `services.openntpd.extraOptions`

Extra options used when launching openntpd.

**Type:** `strings concatenated with " "`

**Default:**

```nix
""
```

**Example:**

```nix
"-s"
```

**Declared in:** [nixos/modules/services/networking/ntp/openntpd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ntp/openntpd.nix)

## `services.openntpd.servers`

The set of NTP servers from which to synchronise.

**Type:** `list of string`

**Default:**

```nix
config.services.ntp.servers
```

**Declared in:** [nixos/modules/services/networking/ntp/openntpd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ntp/openntpd.nix)
