---
title: "programs.anime-downloader"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/anime-downloader.html"
license: "MIT"
options: 3
---

# programs.anime-downloader

## `programs.anime-downloader.enable`

Whether to enable anime-downloader.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/anime-downloader.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/anime-downloader.nix)

## `programs.anime-downloader.package`

The anime-downloader package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.anime-downloader
```

**Declared in:** [home-manager/modules/programs/anime-downloader.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/anime-downloader.nix)

## `programs.anime-downloader.settings`

Configuration settings for anime-downloader. All available options can be found here: <https://anime-downlader.readthedocs.io/en/latest/usage/config.html#config-json>.

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  dl = {
    aria2c_for_torrents = false;
    chunk_size = "10";
    download_dir = ".";
    external_downloader = "{aria2}";
    fallback_qualities = [
      "720p"
      "480p"
      "360p"
    ];
    file_format = "{anime_title}/{anime_title}_{ep_no}";
    force_download = false;
    player = null;
    provider = "twist.moe";
    quality = "1080p";
    skip_download = false;
    url = false;
  };
}
```

**Declared in:** [home-manager/modules/programs/anime-downloader.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/anime-downloader.nix)
