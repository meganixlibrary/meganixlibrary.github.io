---
title: "services.tldr-update"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/tldr-update.html"
license: "MIT"
options: 3
---

# services.tldr-update

## `services.tldr-update.enable`

Whether to enable Automatic updates for the tldr CLI .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/tldr-update.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/tldr-update.nix)

## `services.tldr-update.package`

The tldr package to use.

**Type:** `package`

**Default:**

```nix
pkgs.tldr
```

**Example:**

```nix
tlrc
```

**Declared in:** [home-manager/modules/services/tldr-update.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/tldr-update.nix)

## `services.tldr-update.period`

Systemd timer period to create for scheduled `tldr --update`.

On Linux this is a string as defined by [`systemd.time(7)`](https://www.freedesktop.org/software/systemd/man/systemd.time.html).

On Darwin, it must be one of: hourly, daily, weekly, monthly, semiannually, annually, which are implemented as defined in [`systemd.time(7)`](https://www.freedesktop.org/software/systemd/man/systemd.time.html).

**Type:** `string`

**Default:**

```nix
"weekly"
```

**Declared in:** [home-manager/modules/services/tldr-update.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/tldr-update.nix)
