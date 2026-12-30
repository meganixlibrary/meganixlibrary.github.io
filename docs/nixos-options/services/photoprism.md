---
title: "services.photoprism"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.photoprism"
license: "MIT"
options: 12
---

# services.photoprism

## `services.photoprism.enable`

Whether to enable Photoprism web server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/photoprism.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/photoprism.nix)

## `services.photoprism.package`

The photoprism package to use.

**Type:** `package`

**Default:**

```nix
pkgs.photoprism
```

**Declared in:** [nixos/modules/services/web-apps/photoprism.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/photoprism.nix)

## `services.photoprism.address`

Web interface address.

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/web-apps/photoprism.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/photoprism.nix)

## `services.photoprism.databasePasswordFile`

Database password file.

**Type:** `null or absolute path not in the Nix store`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/photoprism.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/photoprism.nix)

## `services.photoprism.group`

Group under which photoprism runs.

**Type:** `string`

**Default:**

```nix
"photoprism"
```

**Declared in:** [nixos/modules/services/web-apps/photoprism.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/photoprism.nix)

## `services.photoprism.importPath`

Relative or absolute to the `originalsPath` from where the files should be imported.

**Type:** `string`

**Default:**

```nix
"import"
```

**Declared in:** [nixos/modules/services/web-apps/photoprism.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/photoprism.nix)

## `services.photoprism.originalsPath`

Storage path of your original media files (photos and videos).

**Type:** `absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/data/photos"
```

**Declared in:** [nixos/modules/services/web-apps/photoprism.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/photoprism.nix)

## `services.photoprism.passwordFile`

Admin password file.

**Type:** `null or absolute path not in the Nix store`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/photoprism.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/photoprism.nix)

## `services.photoprism.port`

Web interface port.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
2342
```

**Declared in:** [nixos/modules/services/web-apps/photoprism.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/photoprism.nix)

## `services.photoprism.settings`

See [the getting-started guide](https://docs.photoprism.app/getting-started/config-options/) for available options.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  PHOTOPRISM_ADMIN_USER = "root";
  PHOTOPRISM_DEFAULT_LOCALE = "de";
}
```

**Declared in:** [nixos/modules/services/web-apps/photoprism.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/photoprism.nix)

## `services.photoprism.storagePath`

Location for sidecar, cache, and database files.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/photoprism"
```

**Declared in:** [nixos/modules/services/web-apps/photoprism.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/photoprism.nix)

## `services.photoprism.user`

User under which photoprism runs.

**Type:** `string`

**Default:**

```nix
"photoprism"
```

**Declared in:** [nixos/modules/services/web-apps/photoprism.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/photoprism.nix)
