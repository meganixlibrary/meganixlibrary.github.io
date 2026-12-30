---
title: "services.mpdscribble"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.mpdscribble"
license: "MIT"
options: 11
---

# services.mpdscribble

## `services.mpdscribble.enable`

Whether to enable mpdscribble, an MPD client which submits info about tracks being played to Last.fm (formerly AudioScrobbler).

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/audio/mpdscribble.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/mpdscribble.nix)

## `services.mpdscribble.endpoints`

Endpoints to scrobble to. If the endpoint is one of "jamendo", "last.fm", "libre.fm", "listenbrainz" the url is set automatically.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "last.fm" = {
    passwordFile = "/run/secrets/lastfm_password";
    username = "foo";
  };
}
```

**Declared in:** [nixos/modules/services/audio/mpdscribble.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/mpdscribble.nix)

## `services.mpdscribble.endpoints.<name>.passwordFile`

File containing the password, either as MD5SUM or cleartext.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/audio/mpdscribble.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/mpdscribble.nix)

## `services.mpdscribble.endpoints.<name>.url`

The url endpoint where the scrobble API is listening.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/audio/mpdscribble.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/mpdscribble.nix)

## `services.mpdscribble.endpoints.<name>.username`

Username for the scrobble service.

**Type:** `string`

**Declared in:** [nixos/modules/services/audio/mpdscribble.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/mpdscribble.nix)

## `services.mpdscribble.host`

Host for the mpdscribble daemon to search for a mpd daemon on.

**Type:** `string`

**Default:**

```nix
if config.services.mpd.settings.bind_to_address != "any"
then config.services.mpd.settings.bind_to_address
else "localhost"
```

**Declared in:** [nixos/modules/services/audio/mpdscribble.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/mpdscribble.nix)

## `services.mpdscribble.journalInterval`

How often should mpdscribble save the journal file? \[seconds\]

**Type:** `signed integer`

**Default:**

```nix
600
```

**Example:**

```nix
60
```

**Declared in:** [nixos/modules/services/audio/mpdscribble.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/mpdscribble.nix)

## `services.mpdscribble.passwordFile`

File containing the password for the mpd daemon. If there is a local mpd configured using [`services.mpd.credentials`](mpd.md#servicesmpdcredentials) the default is automatically set to a matching passwordFile of the local mpd.

**Type:** `null or string`

**Default:**

The first password file with read access configured for MPD when using a local instance,\
otherwise `null`.

**Declared in:** [nixos/modules/services/audio/mpdscribble.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/mpdscribble.nix)

## `services.mpdscribble.port`

Port for the mpdscribble daemon to search for a mpd daemon on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
config.services.mpd.settings.port
```

**Declared in:** [nixos/modules/services/audio/mpdscribble.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/mpdscribble.nix)

## `services.mpdscribble.proxy`

HTTP proxy URL.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/audio/mpdscribble.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/mpdscribble.nix)

## `services.mpdscribble.verbose`

Log level for the mpdscribble daemon.

**Type:** `signed integer`

**Default:**

```nix
1
```

**Declared in:** [nixos/modules/services/audio/mpdscribble.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/mpdscribble.nix)
