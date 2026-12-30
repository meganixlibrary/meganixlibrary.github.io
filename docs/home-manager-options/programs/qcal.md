---
title: "programs.qcal"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/qcal.html"
license: "MIT"
options: 3
---

# programs.qcal

## `programs.qcal.enable`

Whether to enable qcal, a CLI calendar application.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/qcal.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/qcal.nix)

## `programs.qcal.package`

The qcal package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.qcal
```

**Declared in:** [home-manager/modules/programs/qcal.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/qcal.nix)

## `programs.qcal.settings`

Configuration written to `$XDG_CONFIG_HOME/qcal/config.json`. See <https://git.sr.ht/~psic4t/qcal> for supported keys.

`Calendars` defaults to the enabled `accounts.calendar.accounts.<name>.qcal` accounts. Setting it here replaces that list.

Values are written to the Nix store. Use `PasswordCmd` instead of `Password` for calendar credentials.

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  Timezone = "Europe/Vienna";
  DefaultNumDays = 7;
}
```

**Declared in:** [home-manager/modules/programs/qcal.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/qcal.nix)
