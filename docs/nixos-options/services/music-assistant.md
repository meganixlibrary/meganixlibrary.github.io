---
title: "services.music-assistant"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.music-assistant"
license: "MIT"
options: 5
---

# services.music-assistant

## `services.music-assistant.enable`

Whether to enable Music Assistant.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/audio/music-assistant.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/music-assistant.nix)

## `services.music-assistant.package`

The music-assistant package to use.

**Type:** `package`

**Default:**

```nix
pkgs.music-assistant
```

**Declared in:** [nixos/modules/services/audio/music-assistant.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/music-assistant.nix)

## `services.music-assistant.extraOptions`

List of extra options to pass to the music-assistant executable.

**Type:** `list of string`

**Default:**

```nix
[
  "--config"
  "/var/lib/music-assistant"
]
```

**Example:**

```nix
[
  "--log-level"
  "DEBUG"
]
```

**Declared in:** [nixos/modules/services/audio/music-assistant.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/music-assistant.nix)

## `services.music-assistant.openFirewall`

Whether to open required ports for the configured providers. Currently AirPlay, AirPlay Receiver, AriaCast Receiver, Sendspin, Snapcast, Squeezelite and Spotify Connect need port(s) to be opened to properly function.

> **Note:** AirPlay and Spotify Connect must open all random high UDP or TCP ports respectively to function.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/audio/music-assistant.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/music-assistant.nix)

## `services.music-assistant.providers`

List of provider names for which dependencies will be installed.

Providers that need shared service credentials (`spotify`, `qobuz`, `apple_music`, `theaudiodb`, `fanarttv`) do not work out of the box. Register your own credentials with the service and pass them to Music Assistant through the matching `MASS_APP_VAR_*` environment variable:

```nix
services.music-assistant.providers = [ "spotify" ];

systemd.services.music-assistant.environment = {
  MASS_APP_VAR_SPOTIFY_CLIENT_ID = "your-client-id";
};
```

To pass multiple values at once, point Music Assistant at a JSON map of app variables with the `MASS_APP_VARS_FILE` environment variable. The upstream [app_vars.py](https://github.com/music-assistant/server/blob/dev/music_assistant/helpers/app_vars.py) file lists the supported variables and the provider documentation (for example <https://www.music-assistant.io/music-providers/spotify/>) describes the setup steps. Qobuz and Tidal cannot be configured this way, and Spotify restricts apps registered by third parties.

Nixpkgs does not ship these credentials: they are bundled only in the official Music Assistant release builds, are not covered by the Apache-2.0 license of the source code and may not be redistributed (see the upstream [NOTICE file](https://github.com/music-assistant/server/blob/dev/NOTICE)).

**Type:** `list of (one of "abc_radio_network", "acoustid_lookup", "ai_radio", "airplay", "airplay_receiver", "alexa", "ambient_sounds", "amplipi", "apple_music", "ard_audiothek", "ariacast_receiver", "audible", "audiobookshelf", "bandcamp", "bbc_sounds", "bluesound", "bose_soundtouch", "builtin", "chromecast", "coverartarchive", "deezer", "digitally_incorporated", "dlna", "emby", "fanarttv", "fastmcp_server", "filesystem_google_drive", "filesystem_local", "filesystem_nfs", "filesystem_onedrive", "filesystem_smb", "fully_kiosk", "genius_lyrics", "gpodder", "hass", "hass_players", "heos", "hue_entertainment", "ibroadcast", "internet_archive", "itunes_artwork", "itunes_podcasts", "jellyfin", "kion_music", "lastfm_recommendations", "lastfm_scrobble", "listenbrainz_scrobble", "local_audio", "loudness_analysis", "lrclib", "mammamiradio", "milkdrop_visualizer", "mpd", "msx_bridge", "music_quiz", "musicbrainz", "musiccast", "musicme", "neteasecloudmusic", "nicovideo", "nts", "nugs", "openai_compatible", "openai_tts", "opensubsonic", "orf_radiothek", "overcast", "pandora", "party", "phishin", "playlist_metadata", "plex", "plex_connect", "pocketcasts", "podcast_index", "podcastfeed", "profiler", "qobuz", "qqmusic", "radio_playlist", "radiobrowser", "radioparadise", "rain_mood", "recommendations", "roku_media_assistant", "samsung_wam", "sendspin", "sendspin_source", "siriusxm", "smart_fades", "smart_playlist", "snapcast", "somafm", "sonic_analysis", "sonic_similarity", "sonos", "sonos_s1", "soundcloud", "spotify", "spotify_connect", "squeezelite", "storytel", "subsonic_scrobble", "sverigesradio", "sync_group", "teddycloud", "test", "theaudiodb", "tidal", "tunein", "universal_group", "universal_player", "vban_receiver", "webdav", "wiim", "wikipedia", "yandex_music", "yandex_smarthome", "yandex_station", "yandex_ynison", "yousee", "ytmusic", "zvuk_music")`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "opensubsonic"
  "snapcast"
]
```

**Declared in:** [nixos/modules/services/audio/music-assistant.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/music-assistant.nix)
