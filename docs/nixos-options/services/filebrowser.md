---
title: "services.filebrowser"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.filebrowser"
license: "MIT"
options: 11
---

# services.filebrowser

## `services.filebrowser.enable`

Whether to enable FileBrowser.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/filebrowser.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/filebrowser.nix)

## `services.filebrowser.package`

The filebrowser package to use.

**Type:** `package`

**Default:**

```nix
pkgs.filebrowser
```

**Declared in:** [nixos/modules/services/web-apps/filebrowser.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/filebrowser.nix)

## `services.filebrowser.group`

Group under which FileBrowser runs.

**Type:** `string`

**Default:**

```nix
"filebrowser"
```

**Declared in:** [nixos/modules/services/web-apps/filebrowser.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/filebrowser.nix)

## `services.filebrowser.openFirewall`

Whether to enable opening firewall ports for FileBrowser.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/filebrowser.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/filebrowser.nix)

## `services.filebrowser.settings`

Settings for FileBrowser. Refer to <https://filebrowser.org/cli/filebrowser#options> for all supported values.

**Type:** `open submodule of (JSON value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/filebrowser.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/filebrowser.nix)

## `services.filebrowser.settings.address`

The address to listen on.

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/web-apps/filebrowser.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/filebrowser.nix)

## `services.filebrowser.settings.cache-dir`

The directory where FileBrowser stores its cache.

**Type:** `absolute path` (read only)

**Default:**

```nix
"/var/cache/filebrowser"
```

**Declared in:** [nixos/modules/services/web-apps/filebrowser.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/filebrowser.nix)

## `services.filebrowser.settings.database`

The path to FileBrowser's Bolt database.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/filebrowser/database.db"
```

**Declared in:** [nixos/modules/services/web-apps/filebrowser.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/filebrowser.nix)

## `services.filebrowser.settings.port`

The port to listen on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8080
```

**Declared in:** [nixos/modules/services/web-apps/filebrowser.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/filebrowser.nix)

## `services.filebrowser.settings.root`

The directory where FileBrowser stores files.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/filebrowser/data"
```

**Declared in:** [nixos/modules/services/web-apps/filebrowser.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/filebrowser.nix)

## `services.filebrowser.user`

User account under which FileBrowser runs.

**Type:** `string`

**Default:**

```nix
"filebrowser"
```

**Declared in:** [nixos/modules/services/web-apps/filebrowser.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/filebrowser.nix)
