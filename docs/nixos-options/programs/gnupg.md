---
title: "programs.gnupg"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.gnupg"
license: "MIT"
options: 8
---

# programs.gnupg

## `programs.gnupg.package`

The gnupg package to use.

**Type:** `package`

**Default:**

```nix
pkgs.gnupg
```

**Declared in:** [nixos/modules/programs/gnupg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/gnupg.nix)

## `programs.gnupg.agent.enable`

Enables GnuPG agent with socket-activation for every user session.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/programs/gnupg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/gnupg.nix)

## `programs.gnupg.agent.enableBrowserSocket`

Enable browser socket for GnuPG agent.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/programs/gnupg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/gnupg.nix)

## `programs.gnupg.agent.enableExtraSocket`

Enable extra socket for GnuPG agent.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/programs/gnupg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/gnupg.nix)

## `programs.gnupg.agent.enableSSHSupport`

Enable SSH agent support in GnuPG agent. Also sets SSH_AUTH_SOCK environment variable correctly. This will disable socket-activation and thus always start a GnuPG agent per user session.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/programs/gnupg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/gnupg.nix)

## `programs.gnupg.agent.pinentryPackage`

Which pinentry package to use. The path to the mainProgram as defined in the package's meta attributes will be set in /etc/gnupg/gpg-agent.conf. If not set by the user, it'll pick an appropriate flavor depending on the system configuration (qt flavor for lxqt and plasma, gtk2 for xfce, gnome3 on all other systems with X enabled, curses otherwise).

**Type:** `null or package`

**Default:**

matching the configured desktop environment or `pkgs.pinentry-curses`

**Example:**

pkgs.pinentry-gnome3

**Declared in:** [nixos/modules/programs/gnupg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/gnupg.nix)

## `programs.gnupg.agent.settings`

Configuration for /etc/gnupg/gpg-agent.conf. See `gpg-agent(1)` for supported options.

**Type:** `attribute set of (atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  default-cache-ttl = 600;
}
```

**Declared in:** [nixos/modules/programs/gnupg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/gnupg.nix)

## `programs.gnupg.dirmngr.enable`

Enables GnuPG network certificate management daemon with socket-activation for every user session.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/programs/gnupg.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/gnupg.nix)
