---
title: "services.teamspeak3"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.teamspeak3"
license: "MIT"
options: 13
---

# services.teamspeak3

## `services.teamspeak3.enable`

Whether to run the Teamspeak3 voice communication server daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/teamspeak3.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/teamspeak3.nix)

## `services.teamspeak3.dataDir`

Directory to store TS3 database and other state/data files.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/teamspeak3-server"
```

**Declared in:** [nixos/modules/services/networking/teamspeak3.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/teamspeak3.nix)

## `services.teamspeak3.defaultVoicePort`

Default UDP port for clients to connect to virtual servers - used for first virtual server, subsequent ones will open on incrementing port numbers by default.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
9987
```

**Declared in:** [nixos/modules/services/networking/teamspeak3.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/teamspeak3.nix)

## `services.teamspeak3.fileTransferIP`

IP on which the server instance will listen for incoming file transfer connections. Defaults to any IP.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"[::]"
```

**Declared in:** [nixos/modules/services/networking/teamspeak3.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/teamspeak3.nix)

## `services.teamspeak3.fileTransferPort`

TCP port opened for file transfers.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
30033
```

**Declared in:** [nixos/modules/services/networking/teamspeak3.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/teamspeak3.nix)

## `services.teamspeak3.logPath`

Directory to store log files in.

**Type:** `absolute path`

**Default:**

```nix
"/var/log/teamspeak3-server/"
```

**Declared in:** [nixos/modules/services/networking/teamspeak3.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/teamspeak3.nix)

## `services.teamspeak3.openFirewall`

Open ports in the firewall for the TeamSpeak3 server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/teamspeak3.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/teamspeak3.nix)

## `services.teamspeak3.openFirewallServerQuery`

Open ports in the firewall for the TeamSpeak3 serverquery (administration) system. Requires openFirewall.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/teamspeak3.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/teamspeak3.nix)

## `services.teamspeak3.queryHttpPort`

TCP port opened for ServerQuery connections using the HTTP protocol.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
10080
```

**Declared in:** [nixos/modules/services/networking/teamspeak3.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/teamspeak3.nix)

## `services.teamspeak3.queryIP`

IP on which the server instance will listen for incoming ServerQuery connections. Defaults to any IP.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/networking/teamspeak3.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/teamspeak3.nix)

## `services.teamspeak3.queryPort`

TCP port opened for ServerQuery connections using the raw telnet protocol.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
10011
```

**Declared in:** [nixos/modules/services/networking/teamspeak3.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/teamspeak3.nix)

## `services.teamspeak3.querySshPort`

TCP port opened for ServerQuery connections using the SSH protocol.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
10022
```

**Declared in:** [nixos/modules/services/networking/teamspeak3.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/teamspeak3.nix)

## `services.teamspeak3.voiceIP`

IP on which the server instance will listen for incoming voice connections. Defaults to any IP.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"[::]"
```

**Declared in:** [nixos/modules/services/networking/teamspeak3.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/teamspeak3.nix)
