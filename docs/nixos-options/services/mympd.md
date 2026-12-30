---
title: "services.mympd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.mympd"
license: "MIT"
options: 7
---

# services.mympd

## `services.mympd.enable`

Whether to enable MyMPD server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/audio/mympd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/mympd.nix)

## `services.mympd.package`

The mympd package to use.

**Type:** `package`

**Default:**

```nix
pkgs.mympd
```

**Declared in:** [nixos/modules/services/audio/mympd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/mympd.nix)

## `services.mympd.extraGroups`

Additional groups for the systemd service.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "music"
]
```

**Declared in:** [nixos/modules/services/audio/mympd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/mympd.nix)

## `services.mympd.openFirewall`

Open ports needed for the functionality of the program.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/audio/mympd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/mympd.nix)

## `services.mympd.settings`

Manages the configuration files declaratively. For all the configuration options, see <https://jcorporation.github.io/myMPD/020-configuration/configuration-files>.

Each key represents the "File" column from the upstream configuration table, and the value is the content of that file.

**Type:** `open submodule of attribute set of (null or string or boolean or signed integer)`

**Declared in:** [nixos/modules/services/audio/mympd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/mympd.nix)

## `services.mympd.settings.http_port`

The HTTP port where mympd's web interface will be available.

The HTTPS/SSL port can be configured via `config`.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Example:**

```nix
"8080"
```

**Declared in:** [nixos/modules/services/audio/mympd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/mympd.nix)

## `services.mympd.settings.ssl`

Whether to enable listening on the SSL port.

Refer to <https://jcorporation.github.io/myMPD/020-configuration/configuration-files#ssl-options> for more information.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/audio/mympd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/mympd.nix)
