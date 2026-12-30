---
title: "services.calibre-web"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.calibre-web"
license: "MIT"
options: 16
---

# services.calibre-web

## `services.calibre-web.enable`

Whether to enable Calibre-Web.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/calibre-web.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/calibre-web.nix)

## `services.calibre-web.package`

The calibre-web package to use.

**Type:** `package`

**Default:**

```nix
pkgs.calibre-web
```

**Declared in:** [nixos/modules/services/web-apps/calibre-web.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/calibre-web.nix)

## `services.calibre-web.calibrePackage`

The calibre package to use.

**Type:** `package`

**Default:**

```nix
pkgs.calibre
```

**Declared in:** [nixos/modules/services/web-apps/calibre-web.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/calibre-web.nix)

## `services.calibre-web.dataDir`

Where Calibre-Web stores its data. Either an absolute path, or the directory name below `/var/lib`.

**Type:** `string`

**Default:**

```nix
"calibre-web"
```

**Declared in:** [nixos/modules/services/web-apps/calibre-web.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/calibre-web.nix)

## `services.calibre-web.group`

Group account under which Calibre-Web runs.

**Type:** `string`

**Default:**

```nix
"calibre-web"
```

**Declared in:** [nixos/modules/services/web-apps/calibre-web.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/calibre-web.nix)

## `services.calibre-web.listen.ip`

IP address that Calibre-Web should listen on.

**Type:** `string`

**Default:**

```nix
"::1"
```

**Declared in:** [nixos/modules/services/web-apps/calibre-web.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/calibre-web.nix)

## `services.calibre-web.listen.port`

Listen port for Calibre-Web.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8083
```

**Declared in:** [nixos/modules/services/web-apps/calibre-web.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/calibre-web.nix)

## `services.calibre-web.openFirewall`

Open ports in the firewall for the server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/calibre-web.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/calibre-web.nix)

## `services.calibre-web.options.enableBookConversion`

Configure path to the Calibre's ebook-convert in the DB.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/calibre-web.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/calibre-web.nix)

## `services.calibre-web.options.enableBookUploading`

Allow books to be uploaded via Calibre-Web UI.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/calibre-web.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/calibre-web.nix)

## `services.calibre-web.options.enableKepubify`

Whether to enable kepub conversion support.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/calibre-web.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/calibre-web.nix)

## `services.calibre-web.options.calibreLibrary`

Path to Calibre library.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/calibre-web.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/calibre-web.nix)

## `services.calibre-web.options.calibreSplitBookDirectory`

Path to directory to store ebook files.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/calibre-web.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/calibre-web.nix)

## `services.calibre-web.options.reverseProxyAuth.enable`

Enable authorization using auth proxy.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/calibre-web.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/calibre-web.nix)

## `services.calibre-web.options.reverseProxyAuth.header`

Auth proxy header name.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/web-apps/calibre-web.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/calibre-web.nix)

## `services.calibre-web.user`

User account under which Calibre-Web runs.

**Type:** `string`

**Default:**

```nix
"calibre-web"
```

**Declared in:** [nixos/modules/services/web-apps/calibre-web.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/calibre-web.nix)
