---
title: "accounts.email.accounts.<name>.mujmap"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/accounts.html#opt-accounts.email.accounts._name_.mujmap.enable"
license: "MIT"
options: 18
part_of: "accounts/email/accounts.md"
---

# accounts.email.accounts.\<name>.mujmap

## `accounts.email.accounts.<name>.mujmap.enable`

Whether to enable mujmap JMAP synchronization for notmuch.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/mujmap.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mujmap.nix)

## `accounts.email.accounts.<name>.mujmap.notmuchSetupWarning`

Warn if Notmuch is not also enabled for this account.

This can safely be disabled if `mujmap.toml` is managed outside of Home Manager.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/mujmap.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mujmap.nix)

## `accounts.email.accounts.<name>.mujmap.settings`

Settings which are applied to `mujmap.toml` for the account.

See the [mujmap project](https://github.com/elizagamedev/mujmap) for documentation of settings not explicitly covered by this module.

**Type:** `open submodule of (TOML value)`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/mujmap.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mujmap.nix)

## `accounts.email.accounts.<name>.mujmap.settings.auto_create_new_mailboxes`

Whether to create new mailboxes automatically on the server from notmuch tags.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/mujmap.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mujmap.nix)

## `accounts.email.accounts.<name>.mujmap.settings.cache_dir`

The cache directory in which to store mail files while they are being downloaded. The default is operating-system specific.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/mujmap.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mujmap.nix)

## `accounts.email.accounts.<name>.mujmap.settings.fqdn`

Fully qualified domain name of the JMAP service.

mujmap looks up the JMAP SRV record for this host to determine the JMAP session URL. Mutually exclusive with [`accounts.email.accounts.<name>.mujmap.settings.session_url`](#accountsemailaccountsnamemujmapsettingssession_url).

If `null`, defaults to [`accounts.email.accounts.<name>.jmap.host`](../accounts.md#accountsemailaccountsnamejmaphost).

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"example.com"
```

**Declared in:** [home-manager/modules/programs/mujmap.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mujmap.nix)

## `accounts.email.accounts.<name>.mujmap.settings.password_command`

Shell command which will print a password to stdout for basic HTTP authentication.

If `null`, defaults to [`accounts.email.accounts.<name>.passwordCommand`](../accounts.md#accountsemailaccountsnamepasswordcommand).

**Type:** `null or string or list of string`

**Default:**

```nix
null
```

**Example:**

```nix
"pass alice@example.com"
```

**Declared in:** [home-manager/modules/programs/mujmap.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mujmap.nix)

## `accounts.email.accounts.<name>.mujmap.settings.session_url`

Session URL to connect to.

Mutually exclusive with [`accounts.email.accounts.<name>.mujmap.settings.fqdn`](#accountsemailaccountsnamemujmapsettingsfqdn).

If `null`, defaults to [`accounts.email.accounts.<name>.jmap.sessionUrl`](../accounts.md#accountsemailaccountsnamejmapsessionurl).

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"https://jmap.example.com/.well-known/jmap"
```

**Declared in:** [home-manager/modules/programs/mujmap.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mujmap.nix)

## `accounts.email.accounts.<name>.mujmap.settings.tags`

Tag configuration.

Beware that there are quirks that require manual consideration if changing the values of these files; please see <https://github.com/elizagamedev/mujmap/blob/main/mujmap.toml.example> for more details.

**Type:** `open submodule of (TOML value)`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/mujmap.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mujmap.nix)

## `accounts.email.accounts.<name>.mujmap.settings.tags.deleted`

Tag for notmuch to use for messages stored in the mailbox labeled with the `Trash` name attribute.

If set to an empty string, this mailbox *and its child mailboxes* are not synchronized with a tag.

**Type:** `string`

**Default:**

```nix
"deleted"
```

**Declared in:** [home-manager/modules/programs/mujmap.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mujmap.nix)

## `accounts.email.accounts.<name>.mujmap.settings.tags.directory_separator`

Directory separator for mapping notmuch tags to maildirs.

**Type:** `string`

**Default:**

```nix
"/"
```

**Example:**

```nix
"."
```

**Declared in:** [home-manager/modules/programs/mujmap.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mujmap.nix)

## `accounts.email.accounts.<name>.mujmap.settings.tags.important`

Tag for notmuch to use for messages stored in the mailbox labeled with the `Important` name attribute and/or with the `$Important` keyword.

If set to an empty string, this mailbox, *its child mailboxes*, and these keywords are not synchronized with a tag.

**Type:** `string`

**Default:**

```nix
"important"
```

**Declared in:** [home-manager/modules/programs/mujmap.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mujmap.nix)

## `accounts.email.accounts.<name>.mujmap.settings.tags.inbox`

Tag for notmuch to use for messages stored in the mailbox labeled with the `Inbox` name attribute.

If set to an empty string, this mailbox *and its child mailboxes* are not synchronized with a tag.

**Type:** `string`

**Default:**

```nix
"inbox"
```

**Declared in:** [home-manager/modules/programs/mujmap.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mujmap.nix)

## `accounts.email.accounts.<name>.mujmap.settings.tags.lowercase`

If true, translate all mailboxes to lowercase names when mapping to notmuch tags.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/mujmap.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mujmap.nix)

## `accounts.email.accounts.<name>.mujmap.settings.tags.phishing`

Tag for notmuch to use for the IANA `$Phishing` keyword.

If set to an empty string, this keyword is not synchronized with a tag.

**Type:** `string`

**Default:**

```nix
"phishing"
```

**Declared in:** [home-manager/modules/programs/mujmap.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mujmap.nix)

## `accounts.email.accounts.<name>.mujmap.settings.tags.sent`

Tag for notmuch to use for messages stored in the mailbox labeled with the `Sent` name attribute.

If set to an empty string, this mailbox *and its child mailboxes* are not synchronized with a tag.

**Type:** `string`

**Default:**

```nix
"sent"
```

**Declared in:** [home-manager/modules/programs/mujmap.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mujmap.nix)

## `accounts.email.accounts.<name>.mujmap.settings.tags.spam`

Tag for notmuch to use for messages stored in the mailbox labeled with the `Junk` name attribute and/or with the `$Junk` keyword, *except* for messages with the `$NotJunk` keyword.

If set to an empty string, this mailbox, *its child mailboxes*, and these keywords are not synchronized with a tag.

**Type:** `string`

**Default:**

```nix
"spam"
```

**Declared in:** [home-manager/modules/programs/mujmap.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mujmap.nix)

## `accounts.email.accounts.<name>.mujmap.settings.username`

Username for basic HTTP authentication.

If `null`, defaults to [`accounts.email.accounts.<name>.userName`](../accounts.md#accountsemailaccountsnameusername).

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"alice@example.com"
```

**Declared in:** [home-manager/modules/programs/mujmap.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mujmap.nix)
