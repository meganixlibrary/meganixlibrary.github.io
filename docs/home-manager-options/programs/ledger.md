---
title: "programs.ledger"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/ledger.html"
license: "MIT"
options: 4
---

# programs.ledger

## `programs.ledger.enable`

Whether to enable ledger, a double-entry accounting system.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/ledger.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ledger.nix)

## `programs.ledger.package`

The ledger package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.ledger
```

**Declared in:** [home-manager/modules/programs/ledger.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ledger.nix)

## `programs.ledger.extraConfig`

Extra configuration to add to `$XDG_CONFIG_HOME/ledger/ledgerrc`.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
--sort date
--effective
--date-format %Y-%m-%d
```

**Declared in:** [home-manager/modules/programs/ledger.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ledger.nix)

## `programs.ledger.settings`

Configuration written to `$XDG_CONFIG_HOME/ledger/ledgerrc`. See <https://www.ledger-cli.org/3.0/doc/ledger3.html#Detailed-Option-Description> for explanation about possible values.

**Type:** `attribute set of (boolean or signed integer or string or list of string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  date-format = "%Y-%m-%d";
  file = [
    "~/finances/journal.ledger"
    "~/finances/assets.ledger"
    "~/finances/income.ledger"
  ];
  sort = "date";
  strict = true;
}
```

**Declared in:** [home-manager/modules/programs/ledger.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ledger.nix)
