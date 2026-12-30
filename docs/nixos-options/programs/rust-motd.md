---
title: "programs.rust-motd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.rust-motd"
license: "MIT"
options: 5
---

# programs.rust-motd

## `programs.rust-motd.enable`

Whether to enable rust-motd, a Message Of The Day (MOTD) generator.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/rust-motd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/rust-motd.nix)

## `programs.rust-motd.enableMotdInSSHD`

Whether to let `openssh` print the result when entering a new `ssh`-session. By default either nothing or a static file defined via [`users.motd`](../users.md#usersmotd) is printed. Because of that, the latter option is incompatible with this module.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/programs/rust-motd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/rust-motd.nix)

## `programs.rust-motd.order`

The order of the sections in [`programs.rust-motd.settings`](#programsrust-motdsettings). By default they are ordered alphabetically.

Context: since attribute sets in Nix are always ordered alphabetically internally this means that

```nix
{
  uptime = { /* ... */ };
  banner = { /* ... */ };
}
```

will still have `banner` displayed before `uptime`.

To work around that, this option can be used to define the order of all keys, i.e.

```nix
{
  order = [
    "uptime"
    "banner"
  ];
}
```

makes sure that `uptime` is placed before `banner` in the motd.

**Type:** `list of string`

**Default:**

```nix
attrNames cfg.settings
```

**Declared in:** [nixos/modules/programs/rust-motd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/rust-motd.nix)

## `programs.rust-motd.refreshInterval`

Interval in which the `motd(5)` file is refreshed. For possible formats, please refer to [`systemd.time(7)`](https://www.freedesktop.org/software/systemd/man/systemd.time.html).

**Type:** `string`

**Default:**

```nix
"*:0/5"
```

**Declared in:** [nixos/modules/programs/rust-motd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/rust-motd.nix)

## `programs.rust-motd.settings`

Settings on what to generate. Please read the [upstream documentation](https://github.com/rust-motd/rust-motd/blob/main/README.md#configuration) for further information.

**Type:** `attribute set of (TOML value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/programs/rust-motd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/rust-motd.nix)
