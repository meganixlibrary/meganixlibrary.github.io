---
title: "services.ytdl-sub"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.ytdl-sub"
license: "MIT"
options: 9
---

# services.ytdl-sub

## `services.ytdl-sub.package`

The ytdl-sub package to use.

**Type:** `package`

**Default:**

```nix
pkgs.ytdl-sub
```

**Declared in:** [nixos/modules/services/misc/ytdl-sub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/ytdl-sub.nix)

## `services.ytdl-sub.group`

Group under which ytdl-sub runs.

**Type:** `string`

**Default:**

```nix
"ytdl-sub"
```

**Declared in:** [nixos/modules/services/misc/ytdl-sub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/ytdl-sub.nix)

## `services.ytdl-sub.instances`

Configuration for ytdl-sub instances.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/misc/ytdl-sub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/ytdl-sub.nix)

## `services.ytdl-sub.instances.<name>.enable`

Whether to enable ytdl-sub instance.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/ytdl-sub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/ytdl-sub.nix)

## `services.ytdl-sub.instances.<name>.config`

Configuration for ytdl-sub. See <https://ytdl-sub.readthedocs.io/en/latest/config_reference/config_yaml.html> for more information.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  presets = {
    "YouTube Playlist" = {
      download = "{subscription_value}";
      output_options = {
        file_name = "{channel}/{playlist_title}/{playlist_index_padded}_{title}.{ext}";
        maintain_download_archive = true;
        output_directory = "YouTube";
      };
    };
  };
}
```

**Declared in:** [nixos/modules/services/misc/ytdl-sub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/ytdl-sub.nix)

## `services.ytdl-sub.instances.<name>.readWritePaths`

List of paths that ytdl-sub can write to.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/misc/ytdl-sub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/ytdl-sub.nix)

## `services.ytdl-sub.instances.<name>.schedule`

How often to run ytdl-sub. See [`systemd.time(7)`](https://www.freedesktop.org/software/systemd/man/systemd.time.html) for the format.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"0/6:0"
```

**Declared in:** [nixos/modules/services/misc/ytdl-sub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/ytdl-sub.nix)

## `services.ytdl-sub.instances.<name>.subscriptions`

Subscriptions for ytdl-sub. See <https://ytdl-sub.readthedocs.io/en/latest/config_reference/subscription_yaml.html> for more information.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "YouTube Playlist" = {
    "Some Playlist" = "https://www.youtube.com/playlist?list=...";
  };
}
```

**Declared in:** [nixos/modules/services/misc/ytdl-sub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/ytdl-sub.nix)

## `services.ytdl-sub.user`

User account under which ytdl-sub runs.

**Type:** `string`

**Default:**

```nix
"ytdl-sub"
```

**Declared in:** [nixos/modules/services/misc/ytdl-sub.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/ytdl-sub.nix)
