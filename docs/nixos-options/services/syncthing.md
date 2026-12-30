---
title: "services.syncthing"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.syncthing"
license: "MIT"
options: 53
---

# services.syncthing

## `services.syncthing.enable`

Whether to enable Syncthing, a self-hosted open-source alternative to Dropbox and Bittorrent Sync.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/syncthing.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/syncthing.nix)

## `services.syncthing.package`

The syncthing package to use.

**Type:** `package`

**Default:**

```nix
pkgs.syncthing
```

**Declared in:** [nixos/modules/services/networking/syncthing.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/syncthing.nix)

## `services.syncthing.all_proxy`

Overwrites the all_proxy environment variable for the Syncthing process to the given value. This is normally used to let Syncthing connect through a SOCKS5 proxy server. See <https://docs.syncthing.net/users/proxying.html>.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"socks5://address.com:1234"
```

**Declared in:** [nixos/modules/services/networking/syncthing.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/syncthing.nix)

## `services.syncthing.cert`

Path to the `cert.pem` file, which will be copied into Syncthing's [configDir](#servicessyncthingconfigdir).

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/syncthing.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/syncthing.nix)

## `services.syncthing.configDir`

The path where the settings and keys will exist.

**Type:** `absolute path`

**Default:**

- if `stateVersion >= 19.03`:

  ```
  config.services.syncthing.dataDir + "/.config/syncthing"
  ```

- otherwise:

  ```
  config.services.syncthing.dataDir
  ```

**Declared in:** [nixos/modules/services/networking/syncthing.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/syncthing.nix)

## `services.syncthing.dataDir`

The path where synchronised directories will exist.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/syncthing"
```

**Example:**

```nix
"/home/yourUser"
```

**Declared in:** [nixos/modules/services/networking/syncthing.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/syncthing.nix)

## `services.syncthing.databaseDir`

The directory containing the database and logs.

**Type:** `absolute path`

**Default:**

```nix
config.services.syncthing.configDir
```

**Declared in:** [nixos/modules/services/networking/syncthing.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/syncthing.nix)

## `services.syncthing.extraFlags`

Extra flags passed to the syncthing command in the service definition.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--reset-deltas"
]
```

**Declared in:** [nixos/modules/services/networking/syncthing.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/syncthing.nix)

## `services.syncthing.group`

The group to run Syncthing under. By default, a group named `syncthing` will be created.

**Type:** `string`

**Default:**

```nix
"syncthing"
```

**Example:**

```nix
"yourGroup"
```

**Declared in:** [nixos/modules/services/networking/syncthing.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/syncthing.nix)

## `services.syncthing.guiAddress`

The address to serve the web interface at.

**Type:** `string`

**Default:**

```nix
"127.0.0.1:8384"
```

**Declared in:** [nixos/modules/services/networking/syncthing.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/syncthing.nix)

## `services.syncthing.guiPasswordFile`

Path to file containing the plaintext password for Syncthing's GUI.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/syncthing.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/syncthing.nix)

## `services.syncthing.key`

Path to the `key.pem` file, which will be copied into Syncthing's [configDir](#servicessyncthingconfigdir).

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/syncthing.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/syncthing.nix)

## `services.syncthing.openDefaultPorts`

Whether to open the default ports in the firewall: TCP/UDP 22000 for transfers and UDP 21027 for discovery.

If multiple users are running Syncthing on this machine, you will need to manually open a set of ports for each instance and leave this disabled. Alternatively, if you are running only a single instance on this machine using the default ports, enable this.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/syncthing.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/syncthing.nix)

## `services.syncthing.overrideDevices`

Whether to delete the devices which are not configured via the [devices](#servicessyncthingsettingsdevices) option. If set to `false`, devices added via the web interface will persist and will have to be deleted manually.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/syncthing.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/syncthing.nix)

## `services.syncthing.overrideFolders`

Whether to delete the folders which are not configured via the [folders](#servicessyncthingsettingsfolders) option. If set to `false`, folders added via the web interface will persist and will have to be deleted manually.

**Type:** `boolean`

**Default:**

`true` unless any device has the\
[autoAcceptFolders](#servicessyncthingsettingsdevicesnameautoacceptfolders)\
option set to `true`.

**Declared in:** [nixos/modules/services/networking/syncthing.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/syncthing.nix)

## `services.syncthing.relay.enable`

Whether to enable Syncthing relay service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/syncthing-relay.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/syncthing-relay.nix)

## `services.syncthing.relay.cert`

Path to the `cert.pem` file, which will be copied into `dataDirectory`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/syncthing-relay.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/syncthing-relay.nix)

## `services.syncthing.relay.extraOptions`

Extra command line arguments to pass to strelaysrv.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/syncthing-relay.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/syncthing-relay.nix)

## `services.syncthing.relay.globalRateBps`

Global bandwidth rate limit in bytes per second.

**Type:** `null or (positive integer, meaning >0)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/syncthing-relay.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/syncthing-relay.nix)

## `services.syncthing.relay.key`

Path to the `key.pem` file, which will be copied into `dataDirectory`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/syncthing-relay.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/syncthing-relay.nix)

## `services.syncthing.relay.listenAddress`

Address to listen on for relay traffic.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"1.2.3.4"
```

**Declared in:** [nixos/modules/services/networking/syncthing-relay.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/syncthing-relay.nix)

## `services.syncthing.relay.perSessionRateBps`

Per session bandwidth rate limit in bytes per second.

**Type:** `null or (positive integer, meaning >0)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/syncthing-relay.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/syncthing-relay.nix)

## `services.syncthing.relay.pools`

Relay pools to join. If null, uses the default global pool.

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/syncthing-relay.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/syncthing-relay.nix)

## `services.syncthing.relay.port`

Port to listen on for relay traffic. This port should be added to [`networking.firewall.allowedTCPPorts`](../networking/firewall.md#networkingfirewallallowedtcpports).

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
22067
```

**Declared in:** [nixos/modules/services/networking/syncthing-relay.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/syncthing-relay.nix)

## `services.syncthing.relay.providedBy`

Human-readable description of the provider of the relay (you).

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/syncthing-relay.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/syncthing-relay.nix)

## `services.syncthing.relay.statusListenAddress`

Address to listen on for serving the relay status API.

Set `statusPort` and `statusListenAddress` to `null` to disable the status API.

**Type:** `null or string`

**Default:**

```nix
""
```

**Example:**

```nix
"1.2.3.4"
```

**Declared in:** [nixos/modules/services/networking/syncthing-relay.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/syncthing-relay.nix)

## `services.syncthing.relay.statusPort`

Port to listen on for serving the relay status API. This port should be added to [`networking.firewall.allowedTCPPorts`](../networking/firewall.md#networkingfirewallallowedtcpports).

Set `statusPort` and `statusListenAddress` to `null` to disable the status API.

**Type:** `null or 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
22070
```

**Declared in:** [nixos/modules/services/networking/syncthing-relay.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/syncthing-relay.nix)

## `services.syncthing.relay.token`

Path to the file containing the token. This can be used to run private relays.

> **Warning:** Since syncthing-relay doesn't support passing the token through a file, the token value will be exposed in clear text in the process list.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/syncthing-relay.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/syncthing-relay.nix)

## `services.syncthing.settings`

Extra configuration options for Syncthing. See <https://docs.syncthing.net/users/config.html>. Note that this attribute set does not exactly match the documented xml format. Instead, this is the format of the json rest api. There are slight differences. For example, this xml:

```xml
<options>
  <listenAddress>default</listenAddress>
  <minHomeDiskFree unit="%">1</minHomeDiskFree>
</options>
```

corresponds to the json:

```json
{
  options: {
    listenAddresses = [
      "default"
    ];
    minHomeDiskFree = {
      unit = "%";
      value = 1;
    };
  };
}
```

**Type:** `open submodule of (JSON value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  gui = {
    theme = "black";
  };
  options = {
    localAnnounceEnabled = false;
  };
}
```

**Declared in:** [nixos/modules/services/networking/syncthing.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/syncthing.nix)

## `services.syncthing.settings.devices`

Peers/devices which Syncthing should communicate with.

Note that you can still add devices manually, but those changes will be reverted on restart if [overrideDevices](#servicessyncthingoverridedevices) is enabled.

**Type:** `attribute set of (open submodule of (JSON value))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  bigbox = {
    addresses = [
      "tcp://192.168.0.10:51820"
    ];
    id = "7CFNTQM-IMTJBHJ-3UWRDIU-ZGQJFR6-VCXZ3NB-XUH3KZO-N52ITXR-LAIYUAU";
  };
}
```

**Declared in:** [nixos/modules/services/networking/syncthing.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/syncthing.nix)

## `services.syncthing.settings.devices.<name>.autoAcceptFolders`

Automatically create or share folders that this device advertises at the default path. See <https://docs.syncthing.net/users/config.html?highlight=autoaccept#config-file-format>.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/syncthing.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/syncthing.nix)

## `services.syncthing.settings.devices.<name>.id`

The device ID. See <https://docs.syncthing.net/dev/device-ids.html>.

**Type:** `string`

**Declared in:** [nixos/modules/services/networking/syncthing.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/syncthing.nix)

## `services.syncthing.settings.devices.<name>.name`

The name of the device.

**Type:** `string`

**Default:**

```nix
"‹name›"
```

**Declared in:** [nixos/modules/services/networking/syncthing.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/syncthing.nix)

## `services.syncthing.settings.folders`

Folders which should be shared by Syncthing.

Note that you can still add folders manually, but those changes will be reverted on restart if [overrideFolders](#servicessyncthingoverridefolders) is enabled.

**Type:** `attribute set of (open submodule of (JSON value))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "/home/user/sync" = {
    id = "syncme";
    devices = [ "bigbox" ];
  };
}
```

**Declared in:** [nixos/modules/services/networking/syncthing.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/syncthing.nix)

## `services.syncthing.settings.folders.<name>.enable`

Whether to share this folder. This option is useful when you want to define all folders in one place, but not every machine should share all folders.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/syncthing.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/syncthing.nix)

## `services.syncthing.settings.folders.<name>.copyOwnershipFromParent`

On Unix systems, tries to copy file/folder ownership from the parent directory (the directory it’s located in). Requires running Syncthing as a privileged user, or granting it additional capabilities (e.g. CAP_CHOWN on Linux).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/syncthing.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/syncthing.nix)

## `services.syncthing.settings.folders.<name>.devices`

The devices this folder should be shared with. Each device must be defined in the [devices](#servicessyncthingsettingsdevices) option.

A list of either strings or attribute sets, where values are device names or device configurations.

**Type:** `list of (string or (open submodule of (JSON value)))`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/syncthing.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/syncthing.nix)

## `services.syncthing.settings.folders.<name>.id`

The ID of the folder. Must be the same on all devices.

**Type:** `string`

**Default:**

```nix
"‹name›"
```

**Declared in:** [nixos/modules/services/networking/syncthing.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/syncthing.nix)

## `services.syncthing.settings.folders.<name>.ignorePatterns`

Syncthing can be configured to ignore certain files in a folder using ignore patterns. Enter them as a list of strings, one string per line. See the Syncthing documentation for syntax: <https://docs.syncthing.net/users/ignoring.html> Patterns set using the WebUI will be overridden if you define this option. If you want to override the ignore patterns to be empty, use `ignorePatterns = []`. Deleting the `ignorePatterns` option will not remove the patterns from Syncthing automatically because patterns are only handled by the module if this option is defined. Either use `ignorePatterns = []` before deleting the option or remove the patterns afterwards using the WebUI.

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Example:**

```nix
[
  "// This is a comment"
  "*.part // Firefox downloads and other things"
  "*.crdownload // Chrom(ium|e) downloads"
]
```

**Declared in:** [nixos/modules/services/networking/syncthing.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/syncthing.nix)

## `services.syncthing.settings.folders.<name>.label`

The label of the folder.

**Type:** `string`

**Default:**

```nix
"‹name›"
```

**Declared in:** [nixos/modules/services/networking/syncthing.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/syncthing.nix)

## `services.syncthing.settings.folders.<name>.path`

The path to the folder which should be shared. Only absolute paths (starting with `/`) and paths relative to the [user](#servicessyncthinguser)'s home directory (starting with `~/`) are allowed.

**Type:** `string starting with / or ~/`

**Default:**

```nix
"‹name›"
```

**Declared in:** [nixos/modules/services/networking/syncthing.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/syncthing.nix)

## `services.syncthing.settings.folders.<name>.type`

Controls how the folder is handled by Syncthing. See <https://docs.syncthing.net/users/config.html#config-option-folder.type>.

**Type:** `one of "sendreceive", "sendonly", "receiveonly", "receiveencrypted"`

**Default:**

```nix
"sendreceive"
```

**Declared in:** [nixos/modules/services/networking/syncthing.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/syncthing.nix)

## `services.syncthing.settings.folders.<name>.versioning`

How to keep changed/deleted files with Syncthing. There are 4 different types of versioning with different parameters. See <https://docs.syncthing.net/users/versioning.html>.

**Type:** `null or (open submodule of (JSON value))`

**Default:**

```nix
null
```

**Example:**

```nix
[
  {
    versioning = {
      type = "simple";
      params.keep = "10";
    };
  }
  {
    versioning = {
      type = "trashcan";
      params.cleanoutDays = "1000";
    };
  }
  {
    versioning = {
      type = "staggered";
      fsPath = "/syncthing/backup";
      params = {
        cleanInterval = "3600";
        maxAge = "31536000";
      };
    };
  }
  {
    versioning = {
      type = "external";
      params.versionsPath = pkgs.writers.writeBash "backup" ''
        folderpath="$1"
        filepath="$2"
        rm -rf "$folderpath/$filepath"
      '';
    };
  }
]
```

**Declared in:** [nixos/modules/services/networking/syncthing.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/syncthing.nix)

## `services.syncthing.settings.folders.<name>.versioning.type`

The type of versioning. See <https://docs.syncthing.net/users/versioning.html>.

**Type:** `one of "external", "simple", "staggered", "trashcan"`

**Declared in:** [nixos/modules/services/networking/syncthing.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/syncthing.nix)

## `services.syncthing.settings.options`

The options element contains all other global configuration options

**Type:** `open submodule of (JSON value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/syncthing.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/syncthing.nix)

## `services.syncthing.settings.options.limitBandwidthInLan`

Whether to apply bandwidth limits to devices in the same broadcast domain as the local device.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/syncthing.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/syncthing.nix)

## `services.syncthing.settings.options.localAnnounceEnabled`

Whether to send announcements to the local LAN, also use such announcements to find other devices.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/syncthing.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/syncthing.nix)

## `services.syncthing.settings.options.localAnnouncePort`

The port on which to listen and send IPv4 broadcast announcements to.

**Type:** `null or 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/syncthing.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/syncthing.nix)

## `services.syncthing.settings.options.maxFolderConcurrency`

This option controls how many folders may concurrently be in I/O-intensive operations such as syncing or scanning. The mechanism is described in detail in a [separate chapter](https://docs.syncthing.net/advanced/option-max-concurrency.html).

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/syncthing.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/syncthing.nix)

## `services.syncthing.settings.options.relaysEnabled`

When true, relays will be connected to and potentially used for device to device connections.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/syncthing.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/syncthing.nix)

## `services.syncthing.settings.options.urAccepted`

Whether the user has accepted to submit anonymous usage data. The default, 0, mean the user has not made a choice, and Syncthing will ask at some point in the future. "-1" means no, a number above zero means that that version of usage reporting has been accepted.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/syncthing.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/syncthing.nix)

## `services.syncthing.systemService`

Whether to auto-launch Syncthing as a system service.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/syncthing.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/syncthing.nix)

## `services.syncthing.user`

The user to run Syncthing as. By default, a user named `syncthing` will be created whose home directory is [dataDir](#servicessyncthingdatadir).

**Type:** `string`

**Default:**

```nix
"syncthing"
```

**Example:**

```nix
"yourUser"
```

**Declared in:** [nixos/modules/services/networking/syncthing.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/syncthing.nix)
