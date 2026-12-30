---
title: "services.krill"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.krill"
license: "MIT"
options: 6
---

# services.krill

## `services.krill.enable`

Whether to enable Krill, RPKI CA and Publication Server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/krill.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/krill.nix)

## `services.krill.package`

The krill package to use.

**Type:** `package`

**Default:**

```nix
pkgs.krill
```

**Declared in:** [nixos/modules/services/networking/krill.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/krill.nix)

## `services.krill.environmentFile`

Environment file for krill.

Krill requires an admin token to start. Use this file to provide `KRILL_ADMIN_TOKEN=...` (e.g. via agenix or sops-nix).

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/krill"
```

**Declared in:** [nixos/modules/services/networking/krill.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/krill.nix)

## `services.krill.settings`

Configuration written to `krill.conf`. See <https://krill.docs.nlnetlabs.nl/en/stable/config.html> for available options.

**Type:** `open submodule of (TOML value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/krill.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/krill.nix)

## `services.krill.settings.log_type`

Where Krill logs to.

**Type:** `one of "stderr", "file", "syslog"`

**Default:**

```nix
"stderr"
```

**Declared in:** [nixos/modules/services/networking/krill.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/krill.nix)

## `services.krill.settings.storage_uri`

Where Krill stores its data e.g. CA keys and the publication repository. The default keeps it inside service state directory.

**Type:** `string`

**Default:**

```nix
"/var/lib/krill/data"
```

**Declared in:** [nixos/modules/services/networking/krill.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/krill.nix)
