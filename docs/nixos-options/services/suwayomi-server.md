---
title: "services.suwayomi-server"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.suwayomi-server"
license: "MIT"
options: 16
---

# services.suwayomi-server

## `services.suwayomi-server.enable`

Whether to enable Suwayomi, a free and open source manga reader server that runs extensions built for Tachiyomi.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/suwayomi-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/suwayomi-server.nix)

## `services.suwayomi-server.package`

The suwayomi-server package to use.

**Type:** `package`

**Default:**

```nix
pkgs.suwayomi-server
```

**Declared in:** [nixos/modules/services/web-apps/suwayomi-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/suwayomi-server.nix)

## `services.suwayomi-server.dataDir`

The path to the data directory in which Suwayomi-Server will download scans.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/suwayomi-server"
```

**Example:**

```nix
"/var/data/mangas"
```

**Declared in:** [nixos/modules/services/web-apps/suwayomi-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/suwayomi-server.nix)

## `services.suwayomi-server.group`

Group under which Suwayomi-Server runs.

**Type:** `string`

**Default:**

```nix
"suwayomi"
```

**Example:**

```nix
"medias"
```

**Declared in:** [nixos/modules/services/web-apps/suwayomi-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/suwayomi-server.nix)

## `services.suwayomi-server.openFirewall`

Whether to open the firewall for the port in [`services.suwayomi-server.settings.server.port`](#servicessuwayomi-serversettingsserverport).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/suwayomi-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/suwayomi-server.nix)

## `services.suwayomi-server.settings`

Configuration to write to `server.conf`. See <https://github.com/Suwayomi/Suwayomi-Server/wiki/Configuring-Suwayomi-Server> for more information.

**Type:** `open submodule of (HOCON value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  server = {
    socksProxyEnabled = true;
    socksProxyHost = "yourproxyhost.com";
    socksProxyPort = "8080";
  };
}
```

**Declared in:** [nixos/modules/services/web-apps/suwayomi-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/suwayomi-server.nix)

## `services.suwayomi-server.settings.server.basicAuthEnabled`

Whether to enable basic access authentication for Suwayomi-Server. Enabling this option is useful when hosting on a public network/the Internet .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/suwayomi-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/suwayomi-server.nix)

## `services.suwayomi-server.settings.server.basicAuthPasswordFile`

The password file containing the value that you have to provide when authenticating.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/var/secrets/suwayomi-server-password"
```

**Declared in:** [nixos/modules/services/web-apps/suwayomi-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/suwayomi-server.nix)

## `services.suwayomi-server.settings.server.basicAuthUsername`

The username value that you have to provide when authenticating.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/suwayomi-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/suwayomi-server.nix)

## `services.suwayomi-server.settings.server.downloadAsCbz`

Download chapters as `.cbz` files.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/suwayomi-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/suwayomi-server.nix)

## `services.suwayomi-server.settings.server.extensionRepos`

URL of repositories from which the extensions can be installed.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "https://raw.githubusercontent.com/MY_ACCOUNT/MY_REPO/repo/index.min.json"
]
```

**Declared in:** [nixos/modules/services/web-apps/suwayomi-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/suwayomi-server.nix)

## `services.suwayomi-server.settings.server.ip`

The ip that Suwayomi will bind to.

**Type:** `string`

**Default:**

```nix
"0.0.0.0"
```

**Example:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/web-apps/suwayomi-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/suwayomi-server.nix)

## `services.suwayomi-server.settings.server.localSourcePath`

Path to the local source folder.

**Type:** `absolute path`

**Default:**

```nix
suwayomi-server.dataDir
```

**Example:**

```nix
"/var/data/local_mangas"
```

**Declared in:** [nixos/modules/services/web-apps/suwayomi-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/suwayomi-server.nix)

## `services.suwayomi-server.settings.server.port`

The port that Suwayomi will listen to.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8080
```

**Example:**

```nix
4567
```

**Declared in:** [nixos/modules/services/web-apps/suwayomi-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/suwayomi-server.nix)

## `services.suwayomi-server.settings.server.systemTrayEnabled`

Whether to enable a system tray icon, if possible.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/suwayomi-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/suwayomi-server.nix)

## `services.suwayomi-server.user`

User account under which Suwayomi-Server runs.

**Type:** `string`

**Default:**

```nix
"suwayomi"
```

**Example:**

```nix
"root"
```

**Declared in:** [nixos/modules/services/web-apps/suwayomi-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/suwayomi-server.nix)
