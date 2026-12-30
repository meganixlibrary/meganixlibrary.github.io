---
title: "services.seerr"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.seerr"
license: "MIT"
options: 6
---

# services.seerr

## `services.seerr.enable`

Whether to enable Seerr, a requests manager for Jellyfin.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/seerr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/seerr.nix)

## `services.seerr.package`

The seerr package to use.

**Type:** `package`

**Default:**

```nix
pkgs.seerr
```

**Declared in:** [nixos/modules/services/misc/seerr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/seerr.nix)

## `services.seerr.configDir`

Config data directory

**Type:** `absolute path`

**Default:**

`/var/lib/seerr` (or `/var/lib/jellyseerr/config` if [`services.seerr.stateRevision`](#servicesseerrstaterevision) \< 1)

**Declared in:** [nixos/modules/services/misc/seerr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/seerr.nix)

## `services.seerr.openFirewall`

Open port in the firewall for the Seerr web interface.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/seerr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/seerr.nix)

## `services.seerr.port`

The port which the Seerr web UI should listen to.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
5055
```

**Declared in:** [nixos/modules/services/misc/seerr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/seerr.nix)

## `services.seerr.stateRevision`

This option versions the format of state persisted by Seerr. Its default value depends on the value of [`system.stateVersion`](../system.md#systemstateversion).

Users who wish to increment this option will need to take manual migration steps to preserve their data. **If you perform these migrations, rolling back to an older generation will require also reversing the migrations to the state expected by that generation.** The migrations needed to advance to each value of this option are as follows (perform all instructions after the row for the current `stateRevision`, up to and including the row for the new `stateRevision`):

0.  (none)
1.  Move `/var/lib/private/jellyseerr/config` to `/var/lib/private/seerr`, if you have not set [`services.seerr.configDir`](#servicesseerrconfigdir). (If you have set [`services.seerr.configDir`](#servicesseerrconfigdir), you should also have forced `systemd.services.seerr.serviceConfig.StateDirectory`, and in that case `stateRevision` does not affect your configuration.)

Note that you do **not** need to change [`system.stateVersion`](../system.md#systemstateversion) in order to update this option. [`system.stateVersion`](../system.md#systemstateversion) only determines the default value of this option. Most users should not change [`system.stateVersion`](../system.md#systemstateversion) at all.

**Type:** `integer between 0 and 1 (both inclusive)`

**Default:**

If [`system.stateVersion`](../system.md#systemstateversion) is:

- \<26.05: 0
- otherwise: 1

**Declared in:** [nixos/modules/services/misc/seerr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/seerr.nix)
