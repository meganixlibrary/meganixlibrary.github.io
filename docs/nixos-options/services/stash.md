---
title: "services.stash"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.stash"
license: "MIT"
options: 54
---

# services.stash

## `services.stash.enable`

Whether to enable stash.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/stash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/stash.nix)

## `services.stash.package`

The stash package to use.

**Type:** `package`

**Default:**

```nix
pkgs.stash
```

**Declared in:** [nixos/modules/services/web-apps/stash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/stash.nix)

## `services.stash.dataDir`

The directory where Stash stores its files.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/stash"
```

**Declared in:** [nixos/modules/services/web-apps/stash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/stash.nix)

## `services.stash.group`

Group under which Stash runs.

**Type:** `string`

**Default:**

```nix
"stash"
```

**Declared in:** [nixos/modules/services/web-apps/stash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/stash.nix)

## `services.stash.jwtSecretKeyFile`

Path to file containing a secret used to sign JWT tokens.

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/web-apps/stash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/stash.nix)

## `services.stash.mutablePlugins`

Whether to enable Whether plugins/themes can be installed, updated, uninstalled manually..

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/stash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/stash.nix)

## `services.stash.mutableScrapers`

Whether to enable Whether scrapers can be installed, updated, uninstalled manually..

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/stash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/stash.nix)

## `services.stash.mutableSettings`

Whether the Stash config.yml is writeable by Stash.

If `false`, Any config changes done from within Stash UI will be temporary and reset to those defined in [`services.stash.settings`](#servicesstashsettings) upon `Stash.service` restart. If `true`, the [`services.stash.settings`](#servicesstashsettings) will only be used to initialize the Stash configuration if it does not exist, and are subsequently ignored.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/stash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/stash.nix)

## `services.stash.openFirewall`

Open ports in the firewall for the Stash web interface.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/stash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/stash.nix)

## `services.stash.passwordFile`

Path to file containing password for login.

> **Warning:** This option takes precedence over `services.stash.settings.password` ::

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/path/to/password/file"
```

**Declared in:** [nixos/modules/services/web-apps/stash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/stash.nix)

## `services.stash.plugins`

The plugins Stash should be started with.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/web-apps/stash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/stash.nix)

## `services.stash.scrapers`

The scrapers Stash should be started with.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/web-apps/stash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/stash.nix)

## `services.stash.sessionStoreKeyFile`

Path to file containing a secret for session store.

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/web-apps/stash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/stash.nix)

## `services.stash.settings`

Stash configuration

**Type:** `open submodule of (YAML 1.1 value)`

**Declared in:** [nixos/modules/services/web-apps/stash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/stash.nix)

## `services.stash.settings.blobs_path`

Path to blobs

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/stash/blobs"
```

**Declared in:** [nixos/modules/services/web-apps/stash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/stash.nix)

## `services.stash.settings.blobs_storage`

Where to store blobs

**Type:** `one of "FILESYSTEM", "DATABASE"`

**Default:**

```nix
"FILESYSTEM"
```

**Declared in:** [nixos/modules/services/web-apps/stash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/stash.nix)

## `services.stash.settings.cache`

Path to cache

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/stash/cache"
```

**Declared in:** [nixos/modules/services/web-apps/stash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/stash.nix)

## `services.stash.settings.calculate_md5`

Whether to calculate MD5 checksums for scene video files

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/stash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/stash.nix)

## `services.stash.settings.create_image_clip_from_videos`

Create Image Clips from Video extensions when Videos are disabled in Library

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/stash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/stash.nix)

## `services.stash.settings.dangerous_allow_public_without_auth`

Learn more at <https://docs.stashapp.cc/networking/authentication-required-when-accessing-stash-from-the-internet/>

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/stash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/stash.nix)

## `services.stash.settings.database`

Path to the SQLite database

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/stash/go.sqlite"
```

**Declared in:** [nixos/modules/services/web-apps/stash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/stash.nix)

## `services.stash.settings.gallery_cover_regex`

Regex used to identify images as gallery covers

**Type:** `string`

**Default:**

```nix
"(poster|cover|folder|board)\\.[^.]+$"
```

**Declared in:** [nixos/modules/services/web-apps/stash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/stash.nix)

## `services.stash.settings.generated`

Path to generated files

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/stash/generated"
```

**Declared in:** [nixos/modules/services/web-apps/stash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/stash.nix)

## `services.stash.settings.host`

The ip address that Stash should bind to.

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Example:**

```nix
"::1"
```

**Declared in:** [nixos/modules/services/web-apps/stash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/stash.nix)

## `services.stash.settings.no_proxy`

A list of domains for which the proxy must not be used

**Type:** `string`

**Default:**

```nix
"localhost,127.0.0.1,192.168.0.0/16,10.0.0.0/8,172.16.0.0/12"
```

**Declared in:** [nixos/modules/services/web-apps/stash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/stash.nix)

## `services.stash.settings.nobrowser`

If we should not auto-open a browser window on startup

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/stash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/stash.nix)

## `services.stash.settings.notifications_enabled`

If we should send notifications to the desktop

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/stash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/stash.nix)

## `services.stash.settings.parallel_tasks`

Number of parallel tasks to start during scan/generate

**Type:** `signed integer`

**Default:**

```nix
1
```

**Declared in:** [nixos/modules/services/web-apps/stash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/stash.nix)

## `services.stash.settings.plugins_path`

Path to scrapers

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/stash/plugins"
```

**Declared in:** [nixos/modules/services/web-apps/stash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/stash.nix)

## `services.stash.settings.port`

The port that Stash should listen on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
9999
```

**Example:**

```nix
1234
```

**Declared in:** [nixos/modules/services/web-apps/stash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/stash.nix)

## `services.stash.settings.preview_audio`

Include audio stream in previews

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/stash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/stash.nix)

## `services.stash.settings.preview_exclude_end`

Duration of start of video to exclude when generating previews

**Type:** `signed integer`

**Default:**

```nix
0
```

**Declared in:** [nixos/modules/services/web-apps/stash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/stash.nix)

## `services.stash.settings.preview_exclude_start`

Duration of end of video to exclude when generating previews

**Type:** `signed integer`

**Default:**

```nix
0
```

**Declared in:** [nixos/modules/services/web-apps/stash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/stash.nix)

## `services.stash.settings.preview_segment_duration`

Preview segment duration, in seconds

**Type:** `floating point number`

**Default:**

```nix
0.75
```

**Declared in:** [nixos/modules/services/web-apps/stash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/stash.nix)

## `services.stash.settings.preview_segments`

Number of segments in a preview file

**Type:** `signed integer`

**Default:**

```nix
12
```

**Declared in:** [nixos/modules/services/web-apps/stash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/stash.nix)

## `services.stash.settings.scrapers_path`

Path to scrapers

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/stash/scrapers"
```

**Declared in:** [nixos/modules/services/web-apps/stash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/stash.nix)

## `services.stash.settings.security_tripwire_accessed_from_public_internet`

Learn more at <https://docs.stashapp.cc/networking/authentication-required-when-accessing-stash-from-the-internet/>

**Type:** `null or string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/web-apps/stash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/stash.nix)

## `services.stash.settings.sequential_scanning`

Modifies behaviour of the scanning functionality to generate support files (previews/sprites/phash) at the same time as fingerprinting/screenshotting

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/stash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/stash.nix)

## `services.stash.settings.show_one_time_moved_notification`

Whether a small notification to inform the user that Stash will no longer show a terminal window, and instead will be available in the tray

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/stash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/stash.nix)

## `services.stash.settings.sound_on_preview`

Enable sound on mouseover previews

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/stash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/stash.nix)

## `services.stash.settings.stash`

Add directories containing your adult videos and images. Stash will use these directories to find videos and/or images during scanning.

**Type:** `list of (submodule)`

**Example:**

```nix
{
  stash = [
    {
      Path = "/media/drive/videos";
      ExcludeImage = true;
    }
  ];
}
```

**Declared in:** [nixos/modules/services/web-apps/stash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/stash.nix)

## `services.stash.settings.stash.*.excludeimage`

Whether to exclude image files from being scanned into Stash

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/stash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/stash.nix)

## `services.stash.settings.stash.*.excludevideo`

Whether to exclude video files from being scanned into Stash

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/stash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/stash.nix)

## `services.stash.settings.stash.*.path`

location of your media files

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/web-apps/stash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/stash.nix)

## `services.stash.settings.stash_boxes`

Stash-box facilitates automated tagging of scenes and performers based on fingerprints and filenames

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
{
  stash_boxes = [
    {
      name = "StashDB";
      endpoint = "https://stashdb.org/graphql";
      apikey = "aaaaaaaaaaaa.bbbbbbbbbbbbbbbbbbbbbbbb.cccccccccccccc";
    }
  ];
}
```

**Declared in:** [nixos/modules/services/web-apps/stash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/stash.nix)

## `services.stash.settings.stash_boxes.*.apikey`

Stash Box API key

**Type:** `string`

**Declared in:** [nixos/modules/services/web-apps/stash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/stash.nix)

## `services.stash.settings.stash_boxes.*.endpoint`

URL to the Stash Box graphql api

**Type:** `string`

**Declared in:** [nixos/modules/services/web-apps/stash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/stash.nix)

## `services.stash.settings.stash_boxes.*.name`

The name of the Stash Box

**Type:** `string`

**Declared in:** [nixos/modules/services/web-apps/stash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/stash.nix)

## `services.stash.settings.theme_color`

Sets the `theme-color` property in the UI

**Type:** `string`

**Default:**

```nix
"#202b33"
```

**Declared in:** [nixos/modules/services/web-apps/stash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/stash.nix)

## `services.stash.settings.ui.frontPageContent`

Search filters to display on the front page.

**Type:** `(list of (attribute set)) or function that evaluates to a(n) list of (attribute set)`

**Default:**

```nix
<function>
```

**Example:**

```nix
presets: [
  # To get the savedFilterId, you can query `{ findSavedFilters(mode: <FilterMode>) { id name } }` on localhost:9999/graphql
  {
    __typename = "SavedFilter";
    savedFilterId = 1;
  }
  # basic custom filter
  {
    __typename = "CustomFilter";
    title = "Random Scenes";
    mode = "SCENES";
    sortBy = "random";
    direction = "DESC";
  }
  presets.recentlyAddedImages
]
```

**Declared in:** [nixos/modules/services/web-apps/stash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/stash.nix)

## `services.stash.settings.video_file_naming_algorithm`

Hash algorithm to use for generated file naming

**Type:** `one of "OSHASH", "MD5"`

**Default:**

```nix
"OSHASH"
```

**Declared in:** [nixos/modules/services/web-apps/stash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/stash.nix)

## `services.stash.settings.write_image_thumbnails`

Write image thumbnails to disk when generating on the fly

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/stash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/stash.nix)

## `services.stash.user`

User under which Stash runs.

**Type:** `string`

**Default:**

```nix
"stash"
```

**Declared in:** [nixos/modules/services/web-apps/stash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/stash.nix)

## `services.stash.username`

Username for login.

> **Warning:** This option takes precedence over `services.stash.settings.username` ::

**Type:** `null or non-empty string`

**Default:**

```nix
null
```

**Example:**

```nix
"admin"
```

**Declared in:** [nixos/modules/services/web-apps/stash.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/stash.nix)
