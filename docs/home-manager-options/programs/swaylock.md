---
title: "programs.swaylock"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/swaylock.html"
license: "MIT"
options: 3
---

# programs.swaylock

## `programs.swaylock.enable`

Whether to enable swaylock.

Note that PAM must be configured to enable swaylock to perform authentication. The package installed through home-manager will *not* be able to unlock the session without this configuration.

On NixOS, this is by default enabled with the sway module, but for other compositors it can currently be enabled using:

```nix
security.pam.services.swaylock = {};
```

On non-NixOS, it is easiest to avoid incompatibility involving PAM by

1.  stopping Home Manager from installing swaylock by setting [`programs.swaylock.package`](#programsswaylockpackage) to `null`; and

2.  instead installing swaylock from your distribution's repository.

**Type:** `boolean`

**Default:**

```nix
true  if state version < 23.05 and settings ≠ { },
false otherwise
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/swaylock.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/swaylock.nix)

## `programs.swaylock.package`

The swaylock package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.swaylock
```

**Declared in:** [home-manager/modules/programs/swaylock.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/swaylock.nix)

## `programs.swaylock.settings`

Default arguments to `swaylock`. An empty set disables configuration generation.

**Type:** `attribute set of (boolean or floating point number or signed integer or absolute path or string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  color = "808080";
  font-size = 24;
  indicator-idle-visible = false;
  indicator-radius = 100;
  line-color = "ffffff";
  show-failed-attempts = true;
}
```

**Declared in:** [home-manager/modules/programs/swaylock.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/swaylock.nix)
