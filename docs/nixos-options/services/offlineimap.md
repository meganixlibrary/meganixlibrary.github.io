---
title: "services.offlineimap"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.offlineimap"
license: "MIT"
options: 6
---

# services.offlineimap

## `services.offlineimap.enable`

Whether to enable OfflineIMAP, a software to dispose your mailbox(es) as a local Maildir(s).

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/mail/offlineimap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/offlineimap.nix)

## `services.offlineimap.package`

The offlineimap package to use.

**Type:** `package`

**Default:**

```nix
pkgs.offlineimap
```

**Declared in:** [nixos/modules/services/mail/offlineimap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/offlineimap.nix)

## `services.offlineimap.install`

Whether to install a user service for Offlineimap. Once the service is started, emails will be fetched automatically.

The service must be manually started for each user with "systemctl --user start offlineimap" or globally through `services.offlineimap.enable`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/mail/offlineimap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/offlineimap.nix)

## `services.offlineimap.onCalendar`

How often is offlineimap started. Default is '\*:0/3' meaning every 3 minutes. See [`systemd.time(7)`](https://www.freedesktop.org/software/systemd/man/systemd.time.html) for more information about the format.

**Type:** `string`

**Default:**

```nix
"*:0/3"
```

**Declared in:** [nixos/modules/services/mail/offlineimap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/offlineimap.nix)

## `services.offlineimap.path`

List of derivations to put in Offlineimap's path.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ pkgs.pass pkgs.bash pkgs.notmuch ]
```

**Declared in:** [nixos/modules/services/mail/offlineimap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/offlineimap.nix)

## `services.offlineimap.timeoutStartSec`

How long waiting for offlineimap before killing it. Default is '120sec' meaning every 2 minutes. See [`systemd.time(7)`](https://www.freedesktop.org/software/systemd/man/systemd.time.html) for more information about the format.

**Type:** `string`

**Default:**

```nix
"120sec"
```

**Declared in:** [nixos/modules/services/mail/offlineimap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/offlineimap.nix)
