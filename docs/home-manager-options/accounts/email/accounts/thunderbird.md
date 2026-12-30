---
title: "accounts.email.accounts.<name>.thunderbird"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/accounts.html#opt-accounts.email.accounts._name_.thunderbird.enable"
license: "MIT"
options: 14
part_of: "accounts/email/accounts.md"
---

# accounts.email.accounts.\<name>.thunderbird

## `accounts.email.accounts.<name>.thunderbird.enable`

Whether to enable the Thunderbird mail client for this account.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/thunderbird.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/thunderbird.nix)

## `accounts.email.accounts.<name>.thunderbird.directory`

The name of the LDAP directory to use on this account.

The directory must be defined in `config.programs.thunderbird.profiles.<name>.directories`.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"Company LDAP"
```

**Declared in:** [home-manager/modules/programs/thunderbird.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/thunderbird.nix)

## `accounts.email.accounts.<name>.thunderbird.messageFilters`

List of message filters to add to this Thunderbird account configuration.

Home Manager writes these to Thunderbird's per-account `msgFilterRules.dat` file under the profile mail server directory, for example `ImapMail/<server>/msgFilterRules.dat`.

Thunderbird does not publish a stable reference for all fields in this file. To migrate existing filters, inspect an existing `msgFilterRules.dat` file and translate each filter block into this option.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    action = "Mark read";
    condition = "ALL";
    enabled = true;
    name = "Mark as Read on Archive";
    type = "128";
  }
]
```

**Declared in:** [home-manager/modules/programs/thunderbird.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/thunderbird.nix)

## `accounts.email.accounts.<name>.thunderbird.messageFilters.*.enabled`

Whether this filter is currently active.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/thunderbird.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/thunderbird.nix)

## `accounts.email.accounts.<name>.thunderbird.messageFilters.*.action`

Action to perform on matched messages.

**Type:** `string`

**Declared in:** [home-manager/modules/programs/thunderbird.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/thunderbird.nix)

## `accounts.email.accounts.<name>.thunderbird.messageFilters.*.actionValue`

Argument passed to the filter action, e.g. a folder path.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/thunderbird.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/thunderbird.nix)

## `accounts.email.accounts.<name>.thunderbird.messageFilters.*.condition`

Condition to match messages against.

**Type:** `string`

**Declared in:** [home-manager/modules/programs/thunderbird.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/thunderbird.nix)

## `accounts.email.accounts.<name>.thunderbird.messageFilters.*.extraConfig`

Extra settings to apply to the filter

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/thunderbird.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/thunderbird.nix)

## `accounts.email.accounts.<name>.thunderbird.messageFilters.*.name`

Name for the filter.

**Type:** `string`

**Declared in:** [home-manager/modules/programs/thunderbird.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/thunderbird.nix)

## `accounts.email.accounts.<name>.thunderbird.messageFilters.*.text`

The raw text of the filter. Note that this will override all other options.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/thunderbird.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/thunderbird.nix)

## `accounts.email.accounts.<name>.thunderbird.messageFilters.*.type`

Thunderbird filter type bitmask written as the `type="..."` field in `msgFilterRules.dat`.

Thunderbird does not publish a stable table for this bitmask. To reuse an existing value, inspect the account's `msgFilterRules.dat` file and copy the `type="..."` field from a comparable filter.

**Type:** `string`

**Declared in:** [home-manager/modules/programs/thunderbird.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/thunderbird.nix)

## `accounts.email.accounts.<name>.thunderbird.perIdentitySettings`

Extra settings to add to each identity of this Thunderbird account configuration. The `id` given as argument is an automatically generated identifier.

**Type:** `function that evaluates to a(n) attribute set of (boolean or signed integer or string)`

**Default:**

```nix
_: { }
```

**Example:**

```nix
id: {
  "mail.identity.id_${id}.protectSubject" = false;
  "mail.identity.id_${id}.autoEncryptDrafts" = false;
};
```

**Declared in:** [home-manager/modules/programs/thunderbird.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/thunderbird.nix)

## `accounts.email.accounts.<name>.thunderbird.profiles`

List of Thunderbird profiles for which this account should be enabled. If this list is empty (the default), this account will be enabled for all declared profiles.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "profile1"
  "profile2"
]
```

**Declared in:** [home-manager/modules/programs/thunderbird.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/thunderbird.nix)

## `accounts.email.accounts.<name>.thunderbird.settings`

Extra settings to add to this Thunderbird account configuration. The `id` given as argument is an automatically generated account identifier.

**Type:** `function that evaluates to a(n) attribute set of (boolean or signed integer or string)`

**Default:**

```nix
_: { }
```

**Example:**

```nix
id: {
  "mail.server.server_${id}.check_new_mail" = false;
};
```

**Declared in:** [home-manager/modules/programs/thunderbird.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/thunderbird.nix)
