---
title: "services.amule"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.amule"
license: "MIT"
options: 28
---

# services.amule

## `services.amule.enable`

Whether to enable aMule daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/amuled.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/amuled.nix)

## `services.amule.package`

The amule-daemon package to use.

**Type:** `package`

**Default:**

```nix
pkgs.amule-daemon
```

**Declared in:** [nixos/modules/services/networking/amuled.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/amuled.nix)

## `services.amule.AmuleApiAdminPasswordFile`

File containing the admin password for amuleapi (REST API and Web UI). It is set with `amuleapi --set-admin-pass-stdin` before amuled starts.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/amuled.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/amuled.nix)

## `services.amule.ExternalConnectPasswordFile`

File containing the password for connecting with amule-gui, set this only if you didn't set `settings.ExternalConnect.ECPassword`

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/amuled.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/amuled.nix)

## `services.amule.WebServerPasswordFile`

File containing the password for connecting to the web server, set this only if you didn't set `settings.ExternalConnect.ECPassword`

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/amuled.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/amuled.nix)

## `services.amule.amuleApiPackage`

The amule-api package to use.

**Type:** `package`

**Default:**

```nix
pkgs.amule-api
```

**Declared in:** [nixos/modules/services/networking/amuled.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/amuled.nix)

## `services.amule.amuleWebPackage`

The amule-web package to use.

**Type:** `package`

**Default:**

```nix
pkgs.amule-web
```

**Declared in:** [nixos/modules/services/networking/amuled.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/amuled.nix)

## `services.amule.dataDir`

Directory holding configuration and by default also incoming and temporary files

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/amuled"
```

**Declared in:** [nixos/modules/services/networking/amuled.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/amuled.nix)

## `services.amule.extraArgs`

Additional passed arguments

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/amuled.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/amuled.nix)

## `services.amule.group`

Group under which amule runs

**Type:** `string`

**Default:**

```nix
"amule"
```

**Declared in:** [nixos/modules/services/networking/amuled.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/amuled.nix)

## `services.amule.openAmuleApiPort`

Whether to enable open the amuleapi (REST API and Web UI) port.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/amuled.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/amuled.nix)

## `services.amule.openExternalConnectPort`

Whether to enable open the external connect port.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/amuled.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/amuled.nix)

## `services.amule.openPeerPorts`

Whether to enable open the peer port(s) in the firewall.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/amuled.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/amuled.nix)

## `services.amule.openWebServerPort`

Whether to enable open the web server port.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/amuled.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/amuled.nix)

## `services.amule.settings`

Free form attribute set for aMule settings. The final configuration file is generated merging the default settings with these options.

**Type:** `open submodule of attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  eMule = {
    IncomingDir = "/mnt/hd/amule/Incoming";
    TempDir = "/mnt/hd/amule/Temp";
  };
  AmuleApi.Enabled = 1;
}
```

**Declared in:** [nixos/modules/services/networking/amuled.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/amuled.nix)

## `services.amule.settings.AmuleApi.BindAddress`

Address amuleapi listens on. amuleapi refuses to bind anything other than `127.0.0.1` unless an admin password is set, see [`services.amule.AmuleApiAdminPasswordFile`](#servicesamuleamuleapiadminpasswordfile).

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/networking/amuled.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/amuled.nix)

## `services.amule.settings.AmuleApi.Enabled`

Set to 1 to let amuled spawn amuleapi, the REST API and Web UI replacing the deprecated web server.

**Type:** `one of 0, 1`

**Default:**

```nix
0
```

**Declared in:** [nixos/modules/services/networking/amuled.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/amuled.nix)

## `services.amule.settings.AmuleApi.HttpPort`

amuleapi HTTP port, serving both the REST API and the Web UI

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
4713
```

**Declared in:** [nixos/modules/services/networking/amuled.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/amuled.nix)

## `services.amule.settings.ExternalConnect.ECPassword`

MD5 hash of the password, obtainaible with `echo "<password>" | md5sum | cut -d ' ' -f 1`

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/amuled.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/amuled.nix)

## `services.amule.settings.ExternalConnect.ECPort`

TCP port for external connections, like remote control via amule-gui

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
4712
```

**Declared in:** [nixos/modules/services/networking/amuled.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/amuled.nix)

## `services.amule.settings.WebServer.Enabled`

Set to 1 to enable the web server

**Type:** `one of 0, 1`

**Default:**

```nix
0
```

**Declared in:** [nixos/modules/services/networking/amuled.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/amuled.nix)

## `services.amule.settings.WebServer.Password`

MD5 hash of the password, obtainaible with `echo "<password>" | md5sum | cut -d ' ' -f 1`

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/amuled.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/amuled.nix)

## `services.amule.settings.WebServer.Port`

Web server port

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
4711
```

**Declared in:** [nixos/modules/services/networking/amuled.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/amuled.nix)

## `services.amule.settings.eMule.IncomingDir`

Directory where aMule moves completed downloads. Files in this directory are automatically shared. Ensure the aMule service has write permissions

**Type:** `absolute path`

**Default:**

```nix
${config.services.amule.dataDir}/Incoming
```

**Declared in:** [nixos/modules/services/networking/amuled.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/amuled.nix)

## `services.amule.settings.eMule.Port`

TCP port for eD2k connections. Required for connecting to servers and achieving a High ID.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
4662
```

**Declared in:** [nixos/modules/services/networking/amuled.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/amuled.nix)

## `services.amule.settings.eMule.TempDir`

Directory where aMule stores incomplete downloads (.part/.part.met files).

**Type:** `absolute path`

**Default:**

```nix
${config.services.amule.dataDir}/Temp
```

**Declared in:** [nixos/modules/services/networking/amuled.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/amuled.nix)

## `services.amule.settings.eMule.UDPPort`

UDP port for eD2k traffic (searches, source exchange) and all Kad network communication. Essential for a High ID on both networks and proper Kad functioning.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
4672
```

**Declared in:** [nixos/modules/services/networking/amuled.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/amuled.nix)

## `services.amule.user`

The user the aMule daemon should run as

**Type:** `string`

**Default:**

```nix
"amule"
```

**Declared in:** [nixos/modules/services/networking/amuled.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/amuled.nix)
