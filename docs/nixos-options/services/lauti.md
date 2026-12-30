---
title: "services.lauti"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.lauti"
license: "MIT"
options: 4
---

# services.lauti

## `services.lauti.enable`

Whether to enable Lauti community event calendar web app.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/lauti.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lauti.nix)

## `services.lauti.dataDir`

Data directory for Lauti

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/lauti"
```

**Declared in:** [nixos/modules/services/web-apps/lauti.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lauti.nix)

## `services.lauti.secrets`

A list of files containing the various secrets. Should be in the format expected by systemd's `EnvironmentFile` directory.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/web-apps/lauti.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lauti.nix)

## `services.lauti.settings`

Settings to configure web service. See <https://codeberg.org/Klasse-Methode/lauti/src/branch/main/DEPLOYMENT.md> for available options.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  LAUTI_ADDR = ":1234";
  LAUTI_ADMIN_EMAIL = "admin@example.org";
  LAUTI_TIMEZONE = "Europe/Berlin";
}
```

**Declared in:** [nixos/modules/services/web-apps/lauti.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/lauti.nix)
