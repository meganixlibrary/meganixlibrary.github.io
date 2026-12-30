---
title: "services.ssh-agent-switcher"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.ssh-agent-switcher"
license: "MIT"
options: 2
---

# services.ssh-agent-switcher

## `services.ssh-agent-switcher.enable`

Whether to enable ssh-agent-switcher, a daemon that proxies SSH agent connections to forwarded agents. This allows tmux/screen sessions to access SSH agents across reconnections.

This is a per-user service that automatically starts when you log in via SSH and sets SSH_AUTH_SOCK to point to a stable socket location.

Note: This only activates for SSH sessions, not graphical or console logins.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/ssh-agent-switcher.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/ssh-agent-switcher.nix)

## `services.ssh-agent-switcher.package`

The ssh-agent-switcher package to use.

**Type:** `package`

**Default:**

```nix
pkgs.ssh-agent-switcher
```

**Declared in:** [nixos/modules/services/security/ssh-agent-switcher.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/ssh-agent-switcher.nix)
