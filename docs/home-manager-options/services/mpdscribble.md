---
title: "services.mpdscribble"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/mpdscribble.html"
license: "MIT"
options: 12
---

# services.mpdscribble

## `services.mpdscribble.enable`

Whether to enable mpdscribble, an MPD client which submits info about tracks being played to Last.fm (formerly AudioScrobbler) .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/mpdscribble.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/mpdscribble.nix)

## `services.mpdscribble.package`

The mpdscribble package to use.

**Type:** `package`

**Default:**

```nix
pkgs.mpdscribble
```

**Declared in:** [home-manager/modules/services/mpdscribble.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/mpdscribble.nix)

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

**Declared in:** [home-manager/modules/services/mpdscribble.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/mpdscribble.nix)

## `services.mpdscribble.endpoints.<name>.passwordFile`

File containing the password, either as MD5SUM or cleartext.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/services/mpdscribble.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/mpdscribble.nix)

## `services.mpdscribble.endpoints.<name>.url`

The url endpoint where the scrobble API is listening.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [home-manager/modules/services/mpdscribble.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/mpdscribble.nix)

## `services.mpdscribble.endpoints.<name>.username`

Username for the scrobble service.

**Type:** `string`

**Declared in:** [home-manager/modules/services/mpdscribble.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/mpdscribble.nix)

## `services.mpdscribble.host`

Host for the mpdscribble daemon to search for a mpd daemon on.

**Type:** `string`

**Default:**

```nix
if config.services.mpd.network.listenAddress != "any"
then config.services.mpd.network.listenAddress
else "localhost"
```

**Declared in:** [home-manager/modules/services/mpdscribble.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/mpdscribble.nix)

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

**Declared in:** [home-manager/modules/services/mpdscribble.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/mpdscribble.nix)

## `services.mpdscribble.passwordFile`

File containing the password for the mpd daemon.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/services/mpdscribble.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/mpdscribble.nix)

## `services.mpdscribble.port`

Port for the mpdscribble daemon to search for a mpd daemon on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
config.services.mpd.network.port
```

**Declared in:** [home-manager/modules/services/mpdscribble.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/mpdscribble.nix)

## `services.mpdscribble.proxy`

HTTP proxy URL.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/services/mpdscribble.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/mpdscribble.nix)

## `services.mpdscribble.verbose`

Log level for the mpdscribble daemon.

**Type:** `signed integer`

**Default:**

```nix
1
```

**Declared in:** [home-manager/modules/services/mpdscribble.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/mpdscribble.nix)
