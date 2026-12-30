---
title: "services.aurral"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.aurral"
license: "MIT"
options: 11
---

# services.aurral

## `services.aurral.enable`

Whether to enable Aurral, a self-hosted music discovery, library management, and streaming service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/aurral.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/aurral.nix)

## `services.aurral.package`

The aurral package to use.

**Type:** `package`

**Default:**

```nix
pkgs.aurral
```

**Declared in:** [nixos/modules/services/misc/aurral.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/aurral.nix)

## `services.aurral.dataDir`

The directory where Aurral stores its stateful data.

**Type:** `absolute path not in the Nix store`

**Default:**

```nix
"/var/lib/aurral"
```

**Declared in:** [nixos/modules/services/misc/aurral.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/aurral.nix)

## `services.aurral.directories`

Additional directories to expose to Aurral. The module also exposes the path in `LIBRARY_FOLDER`, falling back to the deprecated `DOWNLOAD_FOLDER`. See BindPaths in [`systemd.exec(5)`](https://www.freedesktop.org/software/systemd/man/systemd.exec.html).

**Type:** `list of absolute path not in the Nix store`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/misc/aurral.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/aurral.nix)

## `services.aurral.environment`

Environment variables passed to the service.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  LIBRARY_FOLDER = "/media/music";
  TRUST_PROXY = "true";
}
```

**Declared in:** [nixos/modules/services/misc/aurral.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/aurral.nix)

## `services.aurral.environmentFile`

Environment file as defined in [`systemd.exec(5)`](https://www.freedesktop.org/software/systemd/man/systemd.exec.html) passed to the service.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/aurral.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/aurral.nix)

## `services.aurral.group`

Group under which Aurral runs.

**Type:** `string`

**Default:**

```nix
"aurral"
```

**Declared in:** [nixos/modules/services/misc/aurral.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/aurral.nix)

## `services.aurral.openFirewall`

Open ports in the firewall for Aurral.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/aurral.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/aurral.nix)

## `services.aurral.plugins`

Plugin packages to install alongside plugins from the web interface. Enable plugins and configure their settings in Aurral. Update or remove packaged plugins through this option. A packaged plugin takes precedence over a web-installed copy with the same ID while it is listed here. Removing a packaged plugin can leave an empty directory under `plugins/` in the data directory. If Aurral reports a missing manifest for that plugin, remove the empty directory with `rmdir`.

Each package must provide `passthru.pluginId` matching its manifest ID and install `manifest.json` and `index.js` at the root of its output.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
with pkgs.aurralPlugins; [ lidarr metadata ]
```

**Declared in:** [nixos/modules/services/misc/aurral.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/aurral.nix)

## `services.aurral.port`

Port number

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
3001
```

**Declared in:** [nixos/modules/services/misc/aurral.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/aurral.nix)

## `services.aurral.user`

User account under which Aurral runs.

**Type:** `string`

**Default:**

```nix
"aurral"
```

**Declared in:** [nixos/modules/services/misc/aurral.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/aurral.nix)
