---
title: "services.mosquitto"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.mosquitto"
license: "MIT"
options: 30
---

# services.mosquitto

## `services.mosquitto.enable`

Whether to enable the MQTT Mosquitto broker.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/mosquitto.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/mosquitto.nix)

## `services.mosquitto.package`

The mosquitto package to use.

**Type:** `package`

**Default:**

```nix
pkgs.mosquitto
```

**Declared in:** [nixos/modules/services/networking/mosquitto.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/mosquitto.nix)

## `services.mosquitto.bridges`

Bridges to build to other MQTT brokers.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/mosquitto.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/mosquitto.nix)

## `services.mosquitto.bridges.<name>.addresses`

Remote endpoints for the bridge.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/mosquitto.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/mosquitto.nix)

## `services.mosquitto.bridges.<name>.addresses.*.address`

Address of the remote MQTT broker.

**Type:** `single-line string`

**Declared in:** [nixos/modules/services/networking/mosquitto.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/mosquitto.nix)

## `services.mosquitto.bridges.<name>.addresses.*.port`

Port of the remote MQTT broker.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
1883
```

**Declared in:** [nixos/modules/services/networking/mosquitto.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/mosquitto.nix)

## `services.mosquitto.bridges.<name>.settings`

Additional settings for this bridge.

**Type:** `open submodule of attribute set of (string, path, bool, or integer)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/mosquitto.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/mosquitto.nix)

## `services.mosquitto.bridges.<name>.topics`

Topic patterns to be shared between the two brokers. Refer to the [ mosquitto.conf documentation](https://mosquitto.org/man/mosquitto-conf-5.html) for details on the format.

**Type:** `list of single-line string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "# both 2 local/topic/ remote/topic/"
]
```

**Declared in:** [nixos/modules/services/networking/mosquitto.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/mosquitto.nix)

## `services.mosquitto.dataDir`

The data directory.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/mosquitto"
```

**Declared in:** [nixos/modules/services/networking/mosquitto.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/mosquitto.nix)

## `services.mosquitto.includeDirs`

Directories to be scanned for further config files to include. Directories will processed in the order given, `*.conf` files in the directory will be read in case-sensitive alphabetical order.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/mosquitto.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/mosquitto.nix)

## `services.mosquitto.listeners`

Listeners to configure on this broker.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/mosquitto.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/mosquitto.nix)

## `services.mosquitto.listeners.*.acl`

Additional ACL items to prepend to the generated ACL file.

**Type:** `list of single-line string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "pattern read #"
  "topic readwrite anon/report/#"
]
```

**Declared in:** [nixos/modules/services/networking/mosquitto.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/mosquitto.nix)

## `services.mosquitto.listeners.*.address`

Address to listen on. Listen on `0.0.0.0`/`::` when unset.

**Type:** `null or single-line string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/mosquitto.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/mosquitto.nix)

## `services.mosquitto.listeners.*.authPlugins`

Authentication plugin to attach to this listener. Refer to the [mosquitto.conf documentation](https://mosquitto.org/man/mosquitto-conf-5.html) for details on authentication plugins.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/mosquitto.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/mosquitto.nix)

## `services.mosquitto.listeners.*.authPlugins.*.denySpecialChars`

Automatically disallow all clients using `#` or `+` in their name/id.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/mosquitto.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/mosquitto.nix)

## `services.mosquitto.listeners.*.authPlugins.*.options`

Options for the plugin. Each key turns into a `plugin_opt_*` line in the config.

**Type:** `attribute set of (string, path, bool, or integer)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/mosquitto.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/mosquitto.nix)

## `services.mosquitto.listeners.*.authPlugins.*.plugin`

Plugin path to load, should be a `.so` file.

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/networking/mosquitto.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/mosquitto.nix)

## `services.mosquitto.listeners.*.omitPasswordAuth`

Omits password checking, allowing anyone to log in with any user name unless other mandatory authentication methods (eg TLS client certificates) are configured.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/mosquitto.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/mosquitto.nix)

## `services.mosquitto.listeners.*.port`

Port to listen on. Must be set to 0 to listen on a unix domain socket.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
1883
```

**Declared in:** [nixos/modules/services/networking/mosquitto.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/mosquitto.nix)

## `services.mosquitto.listeners.*.settings`

Additional settings for this listener.

**Type:** `open submodule of attribute set of (string, path, bool, or integer)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/mosquitto.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/mosquitto.nix)

## `services.mosquitto.listeners.*.users`

A set of users and their passwords and ACLs.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  john = {
    acl = [
      "readwrite john/#"
    ];
    password = "123456";
  };
}
```

**Declared in:** [nixos/modules/services/networking/mosquitto.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/mosquitto.nix)

## `services.mosquitto.listeners.*.users.<name>.acl`

Control client access to topics on the broker.

**Type:** `list of single-line string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "read A/B"
  "readwrite A/#"
]
```

**Declared in:** [nixos/modules/services/networking/mosquitto.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/mosquitto.nix)

## `services.mosquitto.listeners.*.users.<name>.hashedPassword`

Specifies the hashed password for the MQTT User. To generate hashed password install the `mosquitto` package and use `mosquitto_passwd`, then extract the second field (after the `:`) from the generated file.

**Type:** `null or single-line string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/mosquitto.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/mosquitto.nix)

## `services.mosquitto.listeners.*.users.<name>.hashedPasswordFile`

Specifies the path to a file containing the hashed password for the MQTT user. To generate hashed password install the `mosquitto` package and use `mosquitto_passwd`, then remove the `username:` prefix from the generated file. The file is securely passed to mosquitto by leveraging systemd credentials. No special permissions need to be set on this file.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/path/to/file"
```

**Declared in:** [nixos/modules/services/networking/mosquitto.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/mosquitto.nix)

## `services.mosquitto.listeners.*.users.<name>.password`

Specifies the (clear text) password for the MQTT User.

**Type:** `null or single-line string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/mosquitto.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/mosquitto.nix)

## `services.mosquitto.listeners.*.users.<name>.passwordFile`

Specifies the path to a file containing the clear text password for the MQTT user. The file is securely passed to mosquitto by leveraging systemd credentials. No special permissions need to be set on this file.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/path/to/file"
```

**Declared in:** [nixos/modules/services/networking/mosquitto.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/mosquitto.nix)

## `services.mosquitto.logDest`

Destinations to send log messages to.

**Type:** `list of (absolute path or one of "stdout", "stderr", "syslog", "topic", "dlt")`

**Default:**

```nix
[
  "stderr"
]
```

**Declared in:** [nixos/modules/services/networking/mosquitto.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/mosquitto.nix)

## `services.mosquitto.logType`

Types of messages to log.

**Type:** `list of (one of "debug", "error", "warning", "notice", "information", "subscribe", "unsubscribe", "websockets", "none", "all")`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/mosquitto.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/mosquitto.nix)

## `services.mosquitto.persistence`

Enable persistent storage of subscriptions and messages.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/mosquitto.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/mosquitto.nix)

## `services.mosquitto.settings`

Global configuration options for the mosquitto broker.

**Type:** `open submodule of attribute set of (string, path, bool, or integer)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/mosquitto.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/mosquitto.nix)
