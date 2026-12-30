---
title: "programs.himalaya"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/himalaya.html"
license: "MIT"
options: 4
---

# programs.himalaya

## `programs.himalaya.enable`

Whether to enable Himalaya CLI, the CLI to manage emails.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/himalaya](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/himalaya)

## `programs.himalaya.package`

The himalaya package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.himalaya
```

**Declared in:** [home-manager/modules/programs/himalaya](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/himalaya)

## `programs.himalaya.mblaze.saveSent`

Whether a copy of every message sent from `mcom(1)` is appended to the account's sent mailbox, passed as `himalaya message send --save sent`.

`sent` is resolved through the account's `[mailbox.alias]` map, which the module fills in from [`accounts.email.accounts.<name>.folders.sent`](../accounts/email/accounts.md#accountsemailaccountsnamefolderssent). An account that has no sent mailbox is an error rather than a message silently sent without a copy.

Turn this off when the server files its own copy, as a JMAP submission does.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/himalaya/mblaze.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/himalaya/mblaze.nix)

## `programs.himalaya.settings`

Himalaya CLI global configuration. See <https://github.com/pimalaya/himalaya/blob/master/config.sample.toml> for supported values.

**Type:** `open submodule of (TOML value)`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/himalaya](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/himalaya)
