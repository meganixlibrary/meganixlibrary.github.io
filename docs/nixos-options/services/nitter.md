---
title: "services.nitter"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.nitter"
license: "MIT"
options: 42
---

# services.nitter

## `services.nitter.enable`

Whether to enable Nitter, an alternative Twitter front-end.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/nitter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/nitter.nix)

## `services.nitter.package`

The nitter package to use.

**Type:** `package`

**Default:**

```nix
pkgs.nitter
```

**Declared in:** [nixos/modules/services/misc/nitter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/nitter.nix)

## `services.nitter.cache.listMinutes`

How long to cache list info (not the tweets, so keep it high).

**Type:** `signed integer`

**Default:**

```nix
240
```

**Declared in:** [nixos/modules/services/misc/nitter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/nitter.nix)

## `services.nitter.cache.redisConnections`

Redis connection pool size.

**Type:** `signed integer`

**Default:**

```nix
20
```

**Declared in:** [nixos/modules/services/misc/nitter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/nitter.nix)

## `services.nitter.cache.redisHost`

Redis host.

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/misc/nitter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/nitter.nix)

## `services.nitter.cache.redisMaxConnections`

Maximum number of connections to Redis.

New connections are opened when none are available, but if the pool size goes above this, they are closed when released, do not worry about this unless you receive tons of requests per second.

**Type:** `signed integer`

**Default:**

```nix
30
```

**Declared in:** [nixos/modules/services/misc/nitter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/nitter.nix)

## `services.nitter.cache.redisPort`

Redis port.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
6379
```

**Declared in:** [nixos/modules/services/misc/nitter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/nitter.nix)

## `services.nitter.cache.rssMinutes`

How long to cache RSS queries.

**Type:** `signed integer`

**Default:**

```nix
10
```

**Declared in:** [nixos/modules/services/misc/nitter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/nitter.nix)

## `services.nitter.config.enableDebug`

Whether to enable request logs and debug endpoints.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/nitter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/nitter.nix)

## `services.nitter.config.enableRSS`

Whether to enable RSS feeds.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/nitter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/nitter.nix)

## `services.nitter.config.base64Media`

Use base64 encoding for proxied media URLs.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/nitter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/nitter.nix)

## `services.nitter.config.proxy`

URL to a HTTP/HTTPS proxy.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/misc/nitter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/nitter.nix)

## `services.nitter.config.proxyAuth`

Credentials for proxy.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/misc/nitter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/nitter.nix)

## `services.nitter.config.tokenCount`

Minimum amount of usable tokens.

Tokens are used to authorize API requests, but they expire after ~1 hour, and have a limit of 187 requests. The limit gets reset every 15 minutes, and the pool is filled up so there is always at least tokenCount usable tokens. Only increase this if you receive major bursts all the time.

**Type:** `signed integer`

**Default:**

```nix
10
```

**Declared in:** [nixos/modules/services/misc/nitter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/nitter.nix)

## `services.nitter.openFirewall`

Open ports in the firewall for Nitter web interface.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/nitter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/nitter.nix)

## `services.nitter.preferences.autoplayGifs`

Autoplay GIFs.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/nitter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/nitter.nix)

## `services.nitter.preferences.bidiSupport`

Support bidirectional text (makes clicking on tweets harder).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/nitter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/nitter.nix)

## `services.nitter.preferences.hideBanner`

Hide profile banner.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/nitter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/nitter.nix)

## `services.nitter.preferences.hidePins`

Hide pinned tweets.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/nitter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/nitter.nix)

## `services.nitter.preferences.hideReplies`

Hide tweet replies.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/nitter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/nitter.nix)

## `services.nitter.preferences.hideTweetStats`

Hide tweet stats (replies, retweets, likes).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/nitter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/nitter.nix)

## `services.nitter.preferences.hlsPlayback`

Enable HLS video streaming (requires JavaScript).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/nitter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/nitter.nix)

## `services.nitter.preferences.infiniteScroll`

Infinite scrolling (requires JavaScript, experimental!).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/nitter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/nitter.nix)

## `services.nitter.preferences.mp4Playback`

Enable MP4 video playback.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/nitter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/nitter.nix)

## `services.nitter.preferences.muteVideos`

Mute videos by default.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/nitter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/nitter.nix)

## `services.nitter.preferences.proxyVideos`

Proxy video streaming through the server (might be slow).

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/nitter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/nitter.nix)

## `services.nitter.preferences.replaceReddit`

Replace Reddit links with links to this instance (blank to disable).

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"teddit.net"
```

**Declared in:** [nixos/modules/services/misc/nitter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/nitter.nix)

## `services.nitter.preferences.replaceTwitter`

Replace Twitter links with links to this instance (blank to disable).

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"nitter.net"
```

**Declared in:** [nixos/modules/services/misc/nitter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/nitter.nix)

## `services.nitter.preferences.replaceYouTube`

Replace YouTube links with links to this instance (blank to disable).

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"piped.kavin.rocks"
```

**Declared in:** [nixos/modules/services/misc/nitter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/nitter.nix)

## `services.nitter.preferences.squareAvatars`

Square profile pictures.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/nitter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/nitter.nix)

## `services.nitter.preferences.stickyProfile`

Make profile sidebar stick to top.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/nitter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/nitter.nix)

## `services.nitter.preferences.theme`

Instance theme.

**Type:** `string`

**Default:**

```nix
"Nitter"
```

**Declared in:** [nixos/modules/services/misc/nitter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/nitter.nix)

## `services.nitter.redisCreateLocally`

Configure local Redis server for Nitter.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/nitter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/nitter.nix)

## `services.nitter.server.address`

The address to listen on.

**Type:** `string`

**Default:**

```nix
"0.0.0.0"
```

**Example:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/misc/nitter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/nitter.nix)

## `services.nitter.server.hostname`

Hostname of the instance.

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Example:**

```nix
"nitter.net"
```

**Declared in:** [nixos/modules/services/misc/nitter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/nitter.nix)

## `services.nitter.server.httpMaxConnections`

Maximum number of HTTP connections.

**Type:** `signed integer`

**Default:**

```nix
100
```

**Declared in:** [nixos/modules/services/misc/nitter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/nitter.nix)

## `services.nitter.server.https`

Set secure attribute on cookies. Keep it disabled to enable cookies when not using HTTPS.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/nitter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/nitter.nix)

## `services.nitter.server.port`

The port to listen on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8080
```

**Example:**

```nix
8000
```

**Declared in:** [nixos/modules/services/misc/nitter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/nitter.nix)

## `services.nitter.server.staticDir`

Path to the static files directory.

**Type:** `absolute path`

**Default:**

```nix
"${config.services.nitter.package}/share/nitter/public"
```

**Declared in:** [nixos/modules/services/misc/nitter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/nitter.nix)

## `services.nitter.server.title`

Title of the instance.

**Type:** `string`

**Default:**

```nix
"nitter"
```

**Declared in:** [nixos/modules/services/misc/nitter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/nitter.nix)

## `services.nitter.sessionsFile`

Path to the session tokens file.

This file contains a list of session tokens that can be used to access the instance without logging in. The file is in JSONL format, where each line is a JSON object with the following fields:

{"oauth_token":"some_token","oauth_token_secret":"some_secret_key"}

See <https://github.com/zedeus/nitter/wiki/Creating-session-tokens> for more information on session tokens and how to generate them.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/nitter/sessions.jsonl"
```

**Declared in:** [nixos/modules/services/misc/nitter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/nitter.nix)

## `services.nitter.settings`

Add settings here to override NixOS module generated settings.

Check the official repository for the available settings: <https://github.com/zedeus/nitter/blob/master/nitter.example.conf>

**Type:** `attribute set`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/misc/nitter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/nitter.nix)
