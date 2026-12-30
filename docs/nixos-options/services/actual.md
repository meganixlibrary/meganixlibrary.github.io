---
title: "services.actual"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.actual"
license: "MIT"
options: 11
---

# services.actual

## `services.actual.enable`

Whether to enable actual, a privacy focused app for managing your finances.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/actual.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/actual.nix)

## `services.actual.package`

The actual-server package to use.

**Type:** `package`

**Default:**

```nix
pkgs.actual-server
```

**Declared in:** [nixos/modules/services/web-apps/actual.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/actual.nix)

## `services.actual.group`

Group account under which Actual runs.

If null is specified (default), a temporary user will be created by systemd. Otherwise won't be automatically created by the service.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/actual.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/actual.nix)

## `services.actual.openFirewall`

Whether to open the firewall for the specified port.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/actual.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/actual.nix)

## `services.actual.settings`

Server settings, refer to [the documentation](https://actualbudget.org/docs/config/) for available options. You can specify secret values in this configuration by setting `somevalue._secret = "/path/to/file"` instead of setting `somevalue` directly.

**Type:** `open submodule of (JSON value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/actual.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/actual.nix)

## `services.actual.settings.dataDir`

Directory under which Actual runs and saves its data.

Changing this after you already have a working instance may make Actual fail to start, even if you move all files in the data dir. If migration is needed, refer to [this comment](https://github.com/actualbudget/actual/issues/3957#issuecomment-2567076794) for a fix.

**Type:** `string`

**Default:**

```nix
"/var/lib/actual"
```

**Declared in:** [nixos/modules/services/web-apps/actual.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/actual.nix)

## `services.actual.settings.hostname`

The address to listen on

**Type:** `string`

**Default:**

```nix
"::"
```

**Declared in:** [nixos/modules/services/web-apps/actual.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/actual.nix)

## `services.actual.settings.port`

The port to listen on

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
3000
```

**Declared in:** [nixos/modules/services/web-apps/actual.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/actual.nix)

## `services.actual.settings.serverFiles`

The server will put an account.sqlite file in this directory, which will contain the (hashed) server password, a list of all the budget files the server knows about, and the active session token (along with anything else the server may want to store in the future).

**Type:** `string`

**Default:**

```nix
"\${cfg.settings.dataDir}/server-files"
```

**Declared in:** [nixos/modules/services/web-apps/actual.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/actual.nix)

## `services.actual.settings.userFiles`

The server will put all the budget files in this directory as binary blobs.

**Type:** `string`

**Default:**

```nix
"\${cfg.settings.dataDir}/user-files"
```

**Declared in:** [nixos/modules/services/web-apps/actual.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/actual.nix)

## `services.actual.user`

User account under which Actual runs.

If null is specified (default), a temporary user will be created by systemd. Otherwise won't be automatically created by the service.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/actual.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/actual.nix)
