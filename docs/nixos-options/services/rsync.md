---
title: "services.rsync"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.rsync"
license: "MIT"
options: 10
---

# services.rsync

## `services.rsync.enable`

Whether to enable periodic directory syncing via rsync.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/rsync.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/rsync.nix)

## `services.rsync.package`

The rsync package to use.

**Type:** `package`

**Default:**

```nix
pkgs.rsync
```

**Declared in:** [nixos/modules/services/misc/rsync.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/rsync.nix)

## `services.rsync.jobs`

Synchronization jobs to run.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/misc/rsync.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/rsync.nix)

## `services.rsync.jobs.<name>.destination`

Destination directory.

**Type:** `string`

**Example:**

```nix
"/srv/dst"
```

**Declared in:** [nixos/modules/services/misc/rsync.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/rsync.nix)

## `services.rsync.jobs.<name>.group`

The name of an existing user group under which the rsync process should run.

**Type:** `string`

**Default:**

```nix
"root"
```

**Declared in:** [nixos/modules/services/misc/rsync.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/rsync.nix)

## `services.rsync.jobs.<name>.inhibit`

Run the rsync process with an inhibition lock taken; see [`systemd-inhibit(1)`](https://www.freedesktop.org/software/systemd/man/systemd-inhibit.html) for a list of possible operations.

**Type:** `list of string matching the pattern ^[^:]+$`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "sleep"
]
```

**Declared in:** [nixos/modules/services/misc/rsync.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/rsync.nix)

## `services.rsync.jobs.<name>.settings`

Settings that should be passed to rsync via long options. See `rsync(1)` for available options.

**Type:** `attribute set of (boolean or string or signed integer or floating point number or list of (boolean or string or signed integer or floating point number))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  archive = true;
  delete = true;
  mkpath = true;
  verbose = true;
}
```

**Declared in:** [nixos/modules/services/misc/rsync.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/rsync.nix)

## `services.rsync.jobs.<name>.sources`

Source directories.

**Type:** `non-empty (list of string)`

**Example:**

```nix
[
  "/srv/src1/"
  "/srv/src2/"
]
```

**Declared in:** [nixos/modules/services/misc/rsync.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/rsync.nix)

## `services.rsync.jobs.<name>.timerConfig`

When to run the job.

**Type:** `null or (attribute set of (systemd option))`

**Default:**

```nix
{
  OnCalendar = "daily";
  Persistent = true;
}
```

**Declared in:** [nixos/modules/services/misc/rsync.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/rsync.nix)

## `services.rsync.jobs.<name>.user`

The name of an existing user account under which the rsync process should run.

**Type:** `string`

**Default:**

```nix
"root"
```

**Declared in:** [nixos/modules/services/misc/rsync.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/rsync.nix)
