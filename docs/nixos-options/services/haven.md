---
title: "services.haven"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.haven"
license: "MIT"
options: 6
---

# services.haven

## `services.haven.enable`

Whether to enable haven.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/haven.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/haven.nix)

## `services.haven.package`

The haven package to use.

**Type:** `package`

**Default:**

```nix
pkgs.haven
```

**Declared in:** [nixos/modules/services/web-apps/haven.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/haven.nix)

## `services.haven.blastrRelays`

List of relay configurations for blastr

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "relay.example.com"
]
```

**Declared in:** [nixos/modules/services/web-apps/haven.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/haven.nix)

## `services.haven.environmentFile`

Path to a file containing sensitive environment variables. See <https://github.com/bitvora/haven> for documentation. The file should contain environment-variable assignments like: S3_SECRET_KEY=mysecretkey S3_ACCESS_KEY_ID=myaccesskey

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/var/lib/haven/secrets.env"
```

**Declared in:** [nixos/modules/services/web-apps/haven.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/haven.nix)

## `services.haven.importRelays`

List of relay configurations for importing historical events

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "relay.example.com"
]
```

**Declared in:** [nixos/modules/services/web-apps/haven.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/haven.nix)

## `services.haven.settings`

See <https://github.com/bitvora/haven> for documentation.

**Type:** `unspecified value`

**Default:**

```nix
"See <https://github.com/bitvora/haven/blob/master/.env.example>"
```

**Example:**

```nix
{
  RELAY_URL = "relay.example.com";
  OWNER_NPUB = "npub1...";
}
```

**Declared in:** [nixos/modules/services/web-apps/haven.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/haven.nix)
