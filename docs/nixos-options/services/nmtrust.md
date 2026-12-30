---
title: "services.nmtrust"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.nmtrust"
license: "MIT"
options: 10
---

# services.nmtrust

## `services.nmtrust.enable`

Whether to enable network trust management.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/nmtrust.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nmtrust.nix)

## `services.nmtrust.evalFailurePolicy`

How to handle trust evaluation failures (D-Bus errors, NM unavailable). `"untrusted"` (default) is fail-closed: trusted-only units stop. `"offline"` allows units with `allowOffline` to run.

**Type:** `one of "untrusted", "offline"`

**Default:**

```nix
"untrusted"
```

**Declared in:** [nixos/modules/services/networking/nmtrust.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nmtrust.nix)

## `services.nmtrust.excludedConnectionPatterns`

Glob patterns matched against connection names at runtime using fnmatch(3) with FNM_NOESCAPE. Connection names are treated as literal strings (no backslash interpretation). Matching connections are ignored when computing trust state.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/nmtrust.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nmtrust.nix)

## `services.nmtrust.mixedPolicy`

How to treat mixed trust state (some connections trusted, some untrusted).

**Type:** `one of "trusted", "untrusted"`

**Default:**

```nix
"untrusted"
```

**Declared in:** [nixos/modules/services/networking/nmtrust.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nmtrust.nix)

## `services.nmtrust.systemUnits`

System units to bind to the trusted network target. Keys are systemd unit names.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/nmtrust.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nmtrust.nix)

## `services.nmtrust.systemUnits.<name>.allowOffline`

Whether this unit should also run when offline.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/nmtrust.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nmtrust.nix)

## `services.nmtrust.trustedConnections`

List of NetworkManager profile names from `networking.networkmanager.ensureProfiles`. UUIDs are resolved at evaluation time.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/nmtrust.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nmtrust.nix)

## `services.nmtrust.trustedUUIDsExtra`

Additional trusted connection UUIDs not managed via `networking.networkmanager.ensureProfiles`. Must be valid UUID format.

**Type:** `list of string matching the pattern [0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/nmtrust.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nmtrust.nix)

## `services.nmtrust.userUnits`

Per-user units to bind to the trusted network target. Outer keys are usernames, inner keys are systemd unit names. Users must have linger enabled ([`users.users.<name>.linger`](../users/users.md#usersusersnamelinger)).

**Type:** `attribute set of attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  alice = {
    "etesync-dav.service" = { };
    "syncthing.service" = { allowOffline = true; };
  };
}
```

**Declared in:** [nixos/modules/services/networking/nmtrust.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nmtrust.nix)

## `services.nmtrust.userUnits.<name>.<name>.allowOffline`

Whether this unit should also run when offline.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/nmtrust.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nmtrust.nix)
