---
title: "services.transmission"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.transmission"
license: "MIT"
options: 31
---

# services.transmission

## `services.transmission.enable`

Whether to enable the headless Transmission BitTorrent daemon.

Transmission daemon can be controlled via the RPC interface using transmission-remote, the WebUI (http://127.0.0.1:9091/ by default), or other clients like stig or tremc.

Torrents are downloaded to [`services.transmission.home`](#servicestransmissionhome)/Downloads by default and are accessible to users in the "transmission" group.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/torrent/transmission.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/transmission.nix)

## `services.transmission.package`

The transmission package to use.

**Type:** `package`

**Default:**

```nix
''
  if lib.versionAtLeast config.system.stateVersion "25.11" then
    pkgs.transmission_4
  else
    «error message»
''
```

**Example:**

```nix
pkgs.transmission_4
```

**Declared in:** [nixos/modules/services/torrent/transmission.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/transmission.nix)

## `services.transmission.credentialsFile`

Path to a JSON file to be merged with the settings. Useful to merge a file which is better kept out of the Nix store to set secret config parameters like `rpc-password`.

**Type:** `absolute path`

**Default:**

```nix
"/dev/null"
```

**Example:**

```nix
"/var/lib/secrets/transmission/settings.json"
```

**Declared in:** [nixos/modules/services/torrent/transmission.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/transmission.nix)

## `services.transmission.downloadDirPermissions`

If not `null`, is used as the permissions set by `transmission-setup.service` on the directories [`services.transmission.settings.download-dir`](#servicestransmissionsettingsdownload-dir), [`services.transmission.settings.incomplete-dir`](#servicestransmissionsettingsincomplete-dir) and [`services.transmission.settings.watch-dir`](#servicestransmissionsettingswatch-dir). Note that you may also want to change [`services.transmission.settings.umask`](#servicestransmissionsettingsumask).

Keep in mind, that if the default user is used, the `home` directory is locked behind a `750` permission, which affects all subdirectories as well. There are 3 ways to get around this:

1.  (Recommended) add the users that should have access to the group set by [`services.transmission.group`](#servicestransmissiongroup)
2.  Change [`services.transmission.settings.download-dir`](#servicestransmissionsettingsdownload-dir) to be under a directory that has the right permissions
3.  Change `systemd.services.transmission.serviceConfig.StateDirectoryMode` to the same value as this option

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"770"
```

**Declared in:** [nixos/modules/services/torrent/transmission.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/transmission.nix)

## `services.transmission.extraFlags`

Extra flags passed to the transmission command in the service definition.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--log-debug"
]
```

**Declared in:** [nixos/modules/services/torrent/transmission.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/transmission.nix)

## `services.transmission.group`

Group account under which Transmission runs.

**Type:** `string`

**Default:**

```nix
"transmission"
```

**Declared in:** [nixos/modules/services/torrent/transmission.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/transmission.nix)

## `services.transmission.home`

The directory where Transmission will create `.config/transmission-daemon`. as well as `Downloads/` unless [`services.transmission.settings.download-dir`](#servicestransmissionsettingsdownload-dir) is changed, and `.incomplete/` unless [`services.transmission.settings.incomplete-dir`](#servicestransmissionsettingsincomplete-dir) is changed.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/transmission"
```

**Declared in:** [nixos/modules/services/torrent/transmission.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/transmission.nix)

## `services.transmission.openFirewall`

Alias of [`services.transmission.openPeerPorts`](#servicestransmissionopenpeerports).

**Type:** `boolean`

**Declared in:** [nixos/modules/services/torrent/transmission.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/transmission.nix)

## `services.transmission.openPeerPorts`

Whether to enable opening of the peer port(s) in the firewall.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/torrent/transmission.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/transmission.nix)

## `services.transmission.openRPCPort`

Whether to enable opening of the RPC port in the firewall.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/torrent/transmission.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/transmission.nix)

## `services.transmission.performanceNetParameters`

Whether to enable tweaking of kernel parameters to open many more connections at the same time.

Note that you may also want to increase `peer-limit-global`. And be aware that these settings are quite aggressive and might not suite your regular desktop use. For instance, SSH sessions may time out more easily.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/torrent/transmission.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/transmission.nix)

## `services.transmission.settings`

Settings whose options overwrite fields in `.config/transmission-daemon/settings.json` (each time the service starts).

See [Transmission's documentation](https://github.com/transmission/transmission/blob/main/docs/Editing-Configuration-Files.md#options) for documentation of settings not explicitly covered by this module.

**Type:** `open submodule of (JSON value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/torrent/transmission.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/transmission.nix)

## `services.transmission.settings.download-dir`

Directory where to download torrents.

**Type:** `absolute path`

**Default:**

```nix
"${config.services.transmission.home}/Downloads"
```

**Declared in:** [nixos/modules/services/torrent/transmission.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/transmission.nix)

## `services.transmission.settings.incomplete-dir`

When enabled with services.transmission.home [`services.transmission.settings.incomplete-dir-enabled`](#servicestransmissionsettingsincomplete-dir-enabled), new torrents will download the files to this directory. When complete, the files will be moved to download-dir [`services.transmission.settings.download-dir`](#servicestransmissionsettingsdownload-dir).

**Type:** `absolute path`

**Default:**

```nix
"${config.services.transmission.home}/.incomplete"
```

**Declared in:** [nixos/modules/services/torrent/transmission.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/transmission.nix)

## `services.transmission.settings.incomplete-dir-enabled`

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/torrent/transmission.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/transmission.nix)

## `services.transmission.settings.message-level`

Set verbosity of transmission messages.

**Type:** `integer between 0 and 6 (both inclusive)`

**Default:**

```nix
2
```

**Declared in:** [nixos/modules/services/torrent/transmission.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/transmission.nix)

## `services.transmission.settings.peer-port`

The peer port to listen for incoming connections.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
51413
```

**Declared in:** [nixos/modules/services/torrent/transmission.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/transmission.nix)

## `services.transmission.settings.peer-port-random-high`

The maximum peer port to listen to for incoming connections when [`services.transmission.settings.peer-port-random-on-start`](#servicestransmissionsettingspeer-port-random-on-start) is enabled.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
65535
```

**Declared in:** [nixos/modules/services/torrent/transmission.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/transmission.nix)

## `services.transmission.settings.peer-port-random-low`

The minimal peer port to listen to for incoming connections when [`services.transmission.settings.peer-port-random-on-start`](#servicestransmissionsettingspeer-port-random-on-start) is enabled.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
65535
```

**Declared in:** [nixos/modules/services/torrent/transmission.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/transmission.nix)

## `services.transmission.settings.peer-port-random-on-start`

Randomize the peer port.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/torrent/transmission.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/transmission.nix)

## `services.transmission.settings.rpc-bind-address`

Where to listen for RPC connections. Use `0.0.0.0` to listen on all interfaces.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Example:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/torrent/transmission.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/transmission.nix)

## `services.transmission.settings.rpc-port`

The RPC port to listen to.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
9091
```

**Declared in:** [nixos/modules/services/torrent/transmission.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/transmission.nix)

## `services.transmission.settings.script-torrent-done-enabled`

Whether to run [`services.transmission.settings.script-torrent-done-filename`](#servicestransmissionsettingsscript-torrent-done-filename) at torrent completion.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/torrent/transmission.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/transmission.nix)

## `services.transmission.settings.script-torrent-done-filename`

Executable to be run at torrent completion.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/torrent/transmission.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/transmission.nix)

## `services.transmission.settings.trash-original-torrent-files`

Whether to delete torrents added from the [`services.transmission.settings.watch-dir`](#servicestransmissionsettingswatch-dir).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/torrent/transmission.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/transmission.nix)

## `services.transmission.settings.umask`

Sets transmission's file mode creation mask. See the `umask(2)` manpage for more information. Users who want their saved torrents to be world-writable may want to set this value to 0/`"000"`.

**Type:** `signed integer or string`

**Default:**

```nix
"022"
```

**Declared in:** [nixos/modules/services/torrent/transmission.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/transmission.nix)

## `services.transmission.settings.utp-enabled`

Whether to enable [Micro Transport Protocol (µTP)](https://en.wikipedia.org/wiki/Micro_Transport_Protocol).

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/torrent/transmission.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/transmission.nix)

## `services.transmission.settings.watch-dir`

Watch a directory for torrent files and add them to transmission.

**Type:** `absolute path`

**Default:**

```nix
"${config.services.transmission.home}/watchdir"
```

**Declared in:** [nixos/modules/services/torrent/transmission.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/transmission.nix)

## `services.transmission.settings.watch-dir-enabled`

Whether to enable the [`services.transmission.settings.watch-dir`](#servicestransmissionsettingswatch-dir).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/torrent/transmission.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/transmission.nix)

## `services.transmission.user`

User account under which Transmission runs.

**Type:** `string`

**Default:**

```nix
"transmission"
```

**Declared in:** [nixos/modules/services/torrent/transmission.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/transmission.nix)

## `services.transmission.webHome`

If not `null`, sets the value of the `TRANSMISSION_WEB_HOME` environment variable used by the service. Useful for overriding the web interface files, without overriding the transmission package and thus requiring rebuilding it locally. Use this if you want to use an alternative web interface, such as `pkgs.flood-for-transmission`.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"pkgs.flood-for-transmission"
```

**Declared in:** [nixos/modules/services/torrent/transmission.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/transmission.nix)
