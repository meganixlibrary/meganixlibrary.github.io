---
title: "services.mpd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.mpd"
license: "MIT"
options: 16
---

# services.mpd

## `services.mpd.enable`

Whether to enable MPD, the music player daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/audio/mpd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/mpd.nix)

## `services.mpd.credentials`

Credentials and permissions for accessing the mpd server.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    passwordFile = "/var/lib/secrets/mpd_readonly_password";
    permissions = [
      "read"
    ];
  }
  {
    passwordFile = "/var/lib/secrets/mpd_admin_password";
    permissions = [
      "read"
      "add"
      "player"
      "control"
      "admin"
    ];
  }
]
```

**Declared in:** [nixos/modules/services/audio/mpd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/mpd.nix)

## `services.mpd.credentials.*.passwordFile`

Path to file containing the password.

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/audio/mpd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/mpd.nix)

## `services.mpd.credentials.*.permissions`

List of permissions that are granted with this password. Permissions can be "read", "add", "player", "control", "admin".

**Type:** `list of (one of "read", "add", "player", "control", "admin")`

**Default:**

```nix
[
  "read"
]
```

**Declared in:** [nixos/modules/services/audio/mpd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/mpd.nix)

## `services.mpd.dataDir`

The directory where MPD stores its state, tag cache, playlists etc. If left as the default value this directory will automatically be created before the MPD server starts, otherwise the sysadmin is responsible for ensuring the directory exists with appropriate ownership and permissions.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/mpd"
```

**Declared in:** [nixos/modules/services/audio/mpd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/mpd.nix)

## `services.mpd.fluidsynth`

If set, add fluidsynth soundfont `decoder` block.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/audio/mpd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/mpd.nix)

## `services.mpd.group`

Group account under which MPD runs.

**Type:** `string`

**Default:**

```nix
"mpd"
```

**Declared in:** [nixos/modules/services/audio/mpd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/mpd.nix)

## `services.mpd.openFirewall`

Open ports in the firewall for mpd. If `null` (default), you might get a warning asking you to set it explicitly to `true` or `false`, depending upon the value of `services.mpd.settings.bind_to_address`.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/audio/mpd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/mpd.nix)

## `services.mpd.settings`

Configuration for MPD. MPD supports key-value like blocks for settings like `audio_output` and `neighbor`. Some of these blocks can be specified multiple times, so the following configuration:

```txt
audio_output {
    device "iec958:CARD=Intel,DEV=0"
    mixer_control "PCM"
    name "My specific ALSA output"
    type "alsa"
}
audio_output {
    mixer_type "null"
    name "ALSA Null"
    type "alsa"
}
audio_output {
    name "The Pulse"
    type "pulse"
}
```

Can be inserted with:

```nix
audio_output = [
  {
    type = "alsa";
    name = "My specific ALSA output";
    device = "iec958:CARD=Intel,DEV=0";
    mixer_control = "PCM";
  }
  {
    type = "alsa";
    name = "ALSA Null";
    mixer_type = "null";
  }
  {
    type = "pulse";
    name = "The Pulse";
  }
];
```

**Type:** `open submodule of attribute set of (string or signed integer or boolean or absolute path or list of attribute set of (string or signed integer or boolean or absolute path))`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/audio/mpd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/mpd.nix)

## `services.mpd.settings.bind_to_address`

The address for the daemon to listen on. Use `any` to listen on all addresses.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Example:**

```nix
"any"
```

**Declared in:** [nixos/modules/services/audio/mpd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/mpd.nix)

## `services.mpd.settings.db_file`

The path to MPD's database.

**Type:** `null or absolute path`

**Default:**

```nix
"${dataDir}/tag_cache"
```

**Declared in:** [nixos/modules/services/audio/mpd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/mpd.nix)

## `services.mpd.settings.music_directory`

The directory or URI where MPD reads music from. If left as the default value this directory will automatically be created before the MPD server starts, otherwise the sysadmin is responsible for ensuring the directory exists with appropriate ownership and permissions.

**Type:** `absolute path or string matching the pattern ([a-z]+)://.+`

**Default:**

```nix
"${dataDir}/music"
```

**Declared in:** [nixos/modules/services/audio/mpd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/mpd.nix)

## `services.mpd.settings.playlist_directory`

The directory where MPD stores playlists. If left as the default value this directory will automatically be created before the MPD server starts, otherwise the sysadmin is responsible for ensuring the directory exists with appropriate ownership and permissions.

**Type:** `absolute path`

**Default:**

```nix
"${dataDir}/playlists"
```

**Declared in:** [nixos/modules/services/audio/mpd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/mpd.nix)

## `services.mpd.settings.port`

This setting is the TCP port that is desired for the daemon to get assigned to.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
6600
```

**Declared in:** [nixos/modules/services/audio/mpd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/mpd.nix)

## `services.mpd.startWhenNeeded`

If set, `mpd` is socket-activated; that is, instead of having it permanently running as a daemon, systemd will start it on the first incoming connection.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/audio/mpd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/mpd.nix)

## `services.mpd.user`

User account under which MPD runs.

**Type:** `string`

**Default:**

```nix
"mpd"
```

**Declared in:** [nixos/modules/services/audio/mpd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/mpd.nix)
