---
title: "services.epgstation"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.epgstation"
license: "MIT"
options: 15
---

# services.epgstation

## `services.epgstation.enable`

Whether to enable EPGStation: DVR system for Mirakurun-managed TV tuners.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/video/epgstation/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/epgstation/default.nix)

## `services.epgstation.package`

The epgstation package to use.

**Type:** `package`

**Default:**

```nix
pkgs.epgstation
```

**Declared in:** [nixos/modules/services/video/epgstation/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/epgstation/default.nix)

## `services.epgstation.database.name`

Name of the MySQL database that holds EPGStation's data.

**Type:** `string`

**Default:**

```nix
"epgstation"
```

**Declared in:** [nixos/modules/services/video/epgstation/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/epgstation/default.nix)

## `services.epgstation.database.passwordFile`

A file containing the password for the database named `database.name`.

**Type:** `absolute path`

**Example:**

```nix
"/run/keys/epgstation-db-password"
```

**Declared in:** [nixos/modules/services/video/epgstation/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/epgstation/default.nix)

## `services.epgstation.ffmpeg`

The ffmpeg package to use.

**Type:** `package`

**Default:**

```nix
pkgs.ffmpeg-headless
```

**Example:**

```nix
ffmpeg-full
```

**Declared in:** [nixos/modules/services/video/epgstation/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/epgstation/default.nix)

## `services.epgstation.openFirewall`

Open ports in the firewall for the EPGStation web interface.

> **Warning:** Exposing EPGStation to the open internet is generally advised against. Only use it inside a trusted local network, or consider putting it behind a VPN if you want remote access.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/video/epgstation/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/epgstation/default.nix)

## `services.epgstation.settings`

Options to add to config.yml.

Documentation: <https://github.com/l3tnun/EPGStation/blob/master/doc/conf-manual.md>

**Type:** `open submodule of (YAML 1.1 value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  conflictPriority = 10;
  recPriority = 20;
}
```

**Declared in:** [nixos/modules/services/video/epgstation/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/epgstation/default.nix)

## `services.epgstation.settings.clientSocketioPort`

Socket.io port that the web client is going to connect to. This may be different from [`services.epgstation.settings.socketioPort`](#servicesepgstationsettingssocketioport) if EPGStation is hidden behind a reverse proxy.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
config.services.epgstation.settings.socketioPort
```

**Declared in:** [nixos/modules/services/video/epgstation/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/epgstation/default.nix)

## `services.epgstation.settings.concurrentEncodeNum`

The maximum number of encoding jobs that EPGStation would run at the same time.

**Type:** `positive integer, meaning >0`

**Default:**

```nix
1
```

**Declared in:** [nixos/modules/services/video/epgstation/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/epgstation/default.nix)

## `services.epgstation.settings.encode`

Encoding presets for recorded videos.

**Type:** `list of (attribute set)`

**Default:**

```nix
[
  {
    name = "H.264";
    cmd = "%NODE% config.services.epgstation.package/libexec/enc.js";
    suffix = ".mp4";
  }
]
```

**Declared in:** [nixos/modules/services/video/epgstation/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/epgstation/default.nix)

## `services.epgstation.settings.encodeProcessNum`

The maximum number of processes that EPGStation would allow to run at the same time for encoding or streaming videos.

**Type:** `positive integer, meaning >0`

**Default:**

```nix
4
```

**Declared in:** [nixos/modules/services/video/epgstation/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/epgstation/default.nix)

## `services.epgstation.settings.mirakurunPath`

URL to connect to Mirakurun.

**Type:** `string`

**Default:**

```nix
"http+unix://${lib.replaceStrings ["/"] ["%2F"] config.services.mirakurun.unixSocket}"
```

**Example:**

```nix
"http://localhost:40772"
```

**Declared in:** [nixos/modules/services/video/epgstation/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/epgstation/default.nix)

## `services.epgstation.settings.port`

HTTP port for EPGStation to listen on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
20772
```

**Declared in:** [nixos/modules/services/video/epgstation/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/epgstation/default.nix)

## `services.epgstation.settings.socketioPort`

Socket.io port for EPGStation to listen on. It is valid to share ports with [`services.epgstation.settings.port`](#servicesepgstationsettingsport).

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
config.services.epgstation.settings.port + 1
```

**Declared in:** [nixos/modules/services/video/epgstation/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/epgstation/default.nix)

## `services.epgstation.usePreconfiguredStreaming`

Use preconfigured default streaming options.

Upstream defaults: <https://github.com/l3tnun/EPGStation/blob/master/config/config.yml.template>

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/video/epgstation/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/epgstation/default.nix)
