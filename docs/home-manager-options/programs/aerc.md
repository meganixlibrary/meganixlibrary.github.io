---
title: "programs.aerc"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/aerc.html"
license: "MIT"
options: 7
---

# programs.aerc

## `programs.aerc.enable`

Whether to enable aerc.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/aerc](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/aerc)

## `programs.aerc.package`

The aerc package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.aerc
```

**Declared in:** [home-manager/modules/programs/aerc](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/aerc)

## `programs.aerc.extraAccounts`

Extra lines added to `accounts.conf` in aerc's configuration directory. See [`programs.aerc.extraConfig`](#programsaercextraconfig) for the directory location and the permission check that must be disabled for this file.

See `aerc-config(5)`.

**Type:** `strings concatenated with "\n" or attribute set of (strings concatenated with "\n" or attribute set of (values (null, bool, int, string, or float) or a list of values, that will be joined with a comma))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  Work = {
    source = "maildir://~/Maildir/work";
  };
}
```

**Declared in:** [home-manager/modules/programs/aerc](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/aerc)

## `programs.aerc.extraBinds`

Extra lines added to `binds.conf` in aerc's configuration directory (see [`programs.aerc.extraConfig`](#programsaercextraconfig)). Global keybindings can be set in the `global` section.

See `aerc-config(5)`.

**Type:** `strings concatenated with "\n" or attribute set of (strings concatenated with "\n" or attribute set of (values (null, bool, int, string, or float) or a list of values, that will be joined with a comma))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  messages = {
    q = ":quit<Enter>";
  };
}
```

**Declared in:** [home-manager/modules/programs/aerc](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/aerc)

## `programs.aerc.extraConfig`

Extra lines added to `aerc.conf` in aerc's configuration directory. This directory is `$XDG_CONFIG_HOME/aerc`, except on Darwin with [`xdg.enable`](../xdg.md#xdgenable) disabled, where it is `$HOME/Library/Preferences/aerc`.

When Home Manager generates `accounts.conf`, set `programs.aerc.extraConfig.general.unsafe-accounts-conf = true`. Otherwise, aerc refuses to start because the store-backed file cannot have the owner-only permissions that aerc requires by default.

Generated configuration files are world-readable in the Nix store. Retrieve passwords at runtime with [`accounts.email.accounts.<name>.passwordCommand`](../accounts/email/accounts.md#accountsemailaccountsnamepasswordcommand) rather than putting credentials directly in the configuration.

See `aerc-config(5)`.

**Type:** `strings concatenated with "\n" or attribute set of (strings concatenated with "\n" or attribute set of (values (null, bool, int, string, or float) or a list of values, that will be joined with a comma))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  ui = {
    sort = "-r date";
  };
}
```

**Declared in:** [home-manager/modules/programs/aerc](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/aerc)

## `programs.aerc.stylesets`

Stylesets added to `stylesets/` in aerc's configuration directory (see [`programs.aerc.extraConfig`](#programsaercextraconfig)).

See `aerc-stylesets(7)`.

**Type:** `attribute set of (strings concatenated with "\n" or attribute set of (strings concatenated with "\n" or attribute set of (values (null, bool, int, string, or float) or a list of values, that will be joined with a comma)))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{ default = { ui = { "tab.selected.reverse" = "toggle"; }; }; };
```

**Declared in:** [home-manager/modules/programs/aerc](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/aerc)

## `programs.aerc.templates`

Templates added to `templates/` in aerc's configuration directory (see [`programs.aerc.extraConfig`](#programsaercextraconfig)).

See `aerc-templates(7)`.

**Type:** `attribute set of strings concatenated with "\n"`

**Default:**

```nix
{ }
```

**Example:**

```nix
{ new_message = "Hello!"; };
```

**Declared in:** [home-manager/modules/programs/aerc](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/aerc)
