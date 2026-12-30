---
title: "services.qbit-manage"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.qbit-manage"
license: "MIT"
options: 39
---

# services.qbit-manage

## `services.qbit-manage.enable`

Whether to enable qbit-manage.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/torrent/qbit-manage.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/qbit-manage.nix)

## `services.qbit-manage.package`

The qbit-manage package to use.

**Type:** `package`

**Default:**

```nix
pkgs.qbit-manage
```

**Declared in:** [nixos/modules/services/torrent/qbit-manage.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/qbit-manage.nix)

## `services.qbit-manage.commands`

The commands that you want qbm to execute. See <https://github.com/StuffAnThings/qbit_manage/wiki/Commands> for more information.

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/torrent/qbit-manage.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/qbit-manage.nix)

## `services.qbit-manage.commands.catUpdate`

Whether to update your categories.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/torrent/qbit-manage.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/qbit-manage.nix)

## `services.qbit-manage.commands.recheck`

Whether to recheck paused torrents sorted by lowest size. Resume if Completed.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/torrent/qbit-manage.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/qbit-manage.nix)

## `services.qbit-manage.commands.remOrphaned`

Whether to remove orphaned files from your 'root_dir' directory that are not referenced by any torrents.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/torrent/qbit-manage.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/qbit-manage.nix)

## `services.qbit-manage.commands.remUnregistered`

Whether to remove unregistered torrents.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/torrent/qbit-manage.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/qbit-manage.nix)

## `services.qbit-manage.commands.schedule`

Schedule to run every x minutes. If not set it will only run once then exit.

**Type:** `null or (positive integer, meaning >0)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/torrent/qbit-manage.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/qbit-manage.nix)

## `services.qbit-manage.commands.shareLimits`

Whether to control how torrent share limits are set depending on the priority of your grouping.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/torrent/qbit-manage.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/qbit-manage.nix)

## `services.qbit-manage.commands.skipCleanup`

Whether to skip emptying the recycle Bin folder and Orphaned directory.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/torrent/qbit-manage.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/qbit-manage.nix)

## `services.qbit-manage.commands.startupDelay`

Set delay in seconds on the first run of a schedule

**Type:** `null or (positive integer, meaning >0)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/torrent/qbit-manage.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/qbit-manage.nix)

## `services.qbit-manage.commands.tagNoHardLinks`

Whether to tag torrents where the largest file does not have any hardlinks associated with any of the files outside of your qbit-manage root directory.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/torrent/qbit-manage.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/qbit-manage.nix)

## `services.qbit-manage.commands.tagTrackerError`

Whether to tag torrents that do not have a working tracker.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/torrent/qbit-manage.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/qbit-manage.nix)

## `services.qbit-manage.commands.tagUpdate`

Whether to update your tags and/or set seed goals/limit upload speed by tag.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/torrent/qbit-manage.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/qbit-manage.nix)

## `services.qbit-manage.environmentFile`

Path to an environment file to load environment variables from.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/torrent/qbit-manage.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/qbit-manage.nix)

## `services.qbit-manage.extraArgs`

Extra command line arguments to pass to qbit-manage.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/torrent/qbit-manage.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/qbit-manage.nix)

## `services.qbit-manage.group`

Group under which qbit-manage runs.

**Type:** `string`

**Default:**

```nix
"qbit-manage"
```

**Declared in:** [nixos/modules/services/torrent/qbit-manage.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/qbit-manage.nix)

## `services.qbit-manage.settings`

qbit-manage configuration. Will be translated into YAML. For environment variable support, use '!ENV VAR_NAME' as the value. See <https://github.com/StuffAnThings/qbit_manage/wiki/Config-Setup> for more information.

Leave unset to configure without nix.

**Type:** `null or (open submodule of (YAML 1.1 value))`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/torrent/qbit-manage.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/qbit-manage.nix)

## `services.qbit-manage.settings.cat`

A mapping of categories and their associated paths.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  sonarr = "/downloads/completed/sonarr";
  radaarr = "/downloads/completed/radaarr";
}
```

**Declared in:** [nixos/modules/services/torrent/qbit-manage.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/qbit-manage.nix)

## `services.qbit-manage.settings.directory`

This section defines the directories that qbit-manage will be looking into for various parts of the script.

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/torrent/qbit-manage.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/qbit-manage.nix)

## `services.qbit-manage.settings.directory.orphaned_dir`

Path of the Orphaned Directory folder. All files in this folder will be cleaned up based on your orphaned data settings.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/torrent/qbit-manage.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/qbit-manage.nix)

## `services.qbit-manage.settings.directory.recycle_bin`

Path of the RecycleBin folder. All files in this folder will be cleaned up based on your recycle bin settings.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/torrent/qbit-manage.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/qbit-manage.nix)

## `services.qbit-manage.settings.directory.root_dir`

Root downloads directory where you place all your downloads. Used to check for orphaned files, hard links, and unregistered torrents.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/torrent/qbit-manage.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/qbit-manage.nix)

## `services.qbit-manage.settings.directory.torrents_dir`

Path of the qBittorrent BT_backup directory.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/torrent/qbit-manage.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/qbit-manage.nix)

## `services.qbit-manage.settings.qbt`

This section defines your qBittorrent instance

**Type:** `submodule`

**Declared in:** [nixos/modules/services/torrent/qbit-manage.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/qbit-manage.nix)

## `services.qbit-manage.settings.qbt.host`

IP address of your qBittorrent installation.

**Type:** `string`

**Default:**

```nix
"localhost:\${config.services.qbittorrent.webuiPort}"
```

**Declared in:** [nixos/modules/services/torrent/qbit-manage.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/qbit-manage.nix)

## `services.qbit-manage.settings.qbt.pass`

The password of your qBbittorrent webUI.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/torrent/qbit-manage.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/qbit-manage.nix)

## `services.qbit-manage.settings.qbt.user`

The user name of your qBittorrent webUI.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/torrent/qbit-manage.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/qbit-manage.nix)

## `services.qbit-manage.settings.tracker`

Tags based upon the tracker's URL.

**Type:** `attribute set of (submodule)`

**Declared in:** [nixos/modules/services/torrent/qbit-manage.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/qbit-manage.nix)

## `services.qbit-manage.settings.tracker.<name>.cat`

Set the category based on tracker URL. This category option takes priority over the category defined in cat.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/torrent/qbit-manage.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/qbit-manage.nix)

## `services.qbit-manage.settings.tracker.<name>.notifiarr`

Set this to the notifiarr react name. This is used to add indexer reactions to the notifications sent by Notifiarr.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/torrent/qbit-manage.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/qbit-manage.nix)

## `services.qbit-manage.settings.tracker.<name>.tag`

The tracker tag or additional list of tags.

**Type:** `string or list of string`

**Declared in:** [nixos/modules/services/torrent/qbit-manage.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/qbit-manage.nix)

## `services.qbit-manage.user`

User account under which qbit-manage runs.

**Type:** `string`

**Default:**

```nix
"qbit-manage"
```

**Declared in:** [nixos/modules/services/torrent/qbit-manage.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/qbit-manage.nix)

## `services.qbit-manage.webServer`

Web server configuration.

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/torrent/qbit-manage.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/qbit-manage.nix)

## `services.qbit-manage.webServer.enable`

Whether to enable Enable the web server..

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/torrent/qbit-manage.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/qbit-manage.nix)

## `services.qbit-manage.webServer.baseURL`

Base URL path for the web UI (e.g., '/qbit-manage').

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/torrent/qbit-manage.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/qbit-manage.nix)

## `services.qbit-manage.webServer.host`

Hostname for the web server.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/torrent/qbit-manage.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/qbit-manage.nix)

## `services.qbit-manage.webServer.openFirewall`

Whether to enable Open the firewall for webUI..

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/torrent/qbit-manage.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/qbit-manage.nix)

## `services.qbit-manage.webServer.port`

Port number for the web server.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8181
```

**Declared in:** [nixos/modules/services/torrent/qbit-manage.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/qbit-manage.nix)
