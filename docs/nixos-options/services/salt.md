---
title: "services.salt"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.salt"
license: "MIT"
options: 4
---

# services.salt

## `services.salt.master.enable`

Whether to enable Salt configuration management system master service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/admin/salt/master.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/admin/salt/master.nix)

## `services.salt.master.configuration`

Salt master configuration as Nix attribute set.

**Type:** `attribute set`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/admin/salt/master.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/admin/salt/master.nix)

## `services.salt.minion.enable`

Whether to enable Salt configuration management system minion service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/admin/salt/minion.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/admin/salt/minion.nix)

## `services.salt.minion.configuration`

Salt minion configuration as Nix attribute set. See <https://docs.saltstack.com/en/latest/ref/configuration/minion.html> for details.

**Type:** `attribute set`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/admin/salt/minion.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/admin/salt/minion.nix)
