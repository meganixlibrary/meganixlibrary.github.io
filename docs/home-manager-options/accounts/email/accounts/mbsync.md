---
title: "accounts.email.accounts.<name>.mbsync"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/accounts.html#opt-accounts.email.accounts._name_.mbsync.enable"
license: "MIT"
options: 19
part_of: "accounts/email/accounts.md"
---

# accounts.email.accounts.\<name>.mbsync

## `accounts.email.accounts.<name>.mbsync.enable`

Whether to enable synchronization using mbsync.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/mbsync](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mbsync)

## `accounts.email.accounts.<name>.mbsync.create`

Automatically create missing mailboxes within the given mail store.

**Type:** `one of "none", "maildir", "imap", "both"`

**Default:**

```nix
"none"
```

**Example:**

```nix
"maildir"
```

**Declared in:** [home-manager/modules/programs/mbsync](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mbsync)

## `accounts.email.accounts.<name>.mbsync.expunge`

Permanently remove messages marked for deletion from the given mail store.

**Type:** `one of "none", "maildir", "imap", "both"`

**Default:**

```nix
"none"
```

**Example:**

```nix
"both"
```

**Declared in:** [home-manager/modules/programs/mbsync](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mbsync)

## `accounts.email.accounts.<name>.mbsync.extraConfig.account`

Account section extra configuration.

**Type:** `attribute set of (string or signed integer or boolean or list of string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  TLSType = "IMAP";
  TLSVersions = [ "+1.3" "+1.2" "-1.1" ];
  PipelineDepth = 10;
  Timeout = 60;
};
```

**Declared in:** [home-manager/modules/programs/mbsync](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mbsync)

## `accounts.email.accounts.<name>.mbsync.extraConfig.channel`

Per channel extra configuration.

**Type:** `attribute set of (string or signed integer or boolean or list of string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  MaxMessages = 10000;
  MaxSize = "1m";
};
```

**Declared in:** [home-manager/modules/programs/mbsync](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mbsync)

## `accounts.email.accounts.<name>.mbsync.extraConfig.local`

Local store extra configuration.

**Type:** `attribute set of (string or signed integer or boolean or list of string)`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/mbsync](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mbsync)

## `accounts.email.accounts.<name>.mbsync.extraConfig.remote`

Remote store extra configuration.

**Type:** `attribute set of (string or signed integer or boolean or list of string)`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/mbsync](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mbsync)

## `accounts.email.accounts.<name>.mbsync.flatten`

If set, flattens the hierarchy within the maildir by substituting the canonical hierarchy delimiter `/` with this value.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"."
```

**Declared in:** [home-manager/modules/programs/mbsync](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mbsync)

## `accounts.email.accounts.<name>.mbsync.groups`

Some email providers (Gmail) have a different directory hierarchy for synchronized email messages. Namely, when using mbsync without specifying a set of channels into a group, all synchronized directories end up beneath the `[Gmail]/` directory.

This option allows you to specify a group, and subsequently channels that will allow you to sync your mail into an arbitrary hierarchy.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/mbsync](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mbsync)

## `accounts.email.accounts.<name>.mbsync.groups.<name>.channels`

List of channels that should be grouped together into this group. When performing a synchronization, the groups are synchronized, rather than the individual channels.

Using these channels and then grouping them together allows for you to define the maildir hierarchy as you see fit.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/mbsync](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mbsync)

## `accounts.email.accounts.<name>.mbsync.groups.<name>.channels.<name>.extraConfig`

Extra configuration lines to add to *THIS* channel's configuration.

**Type:** `attribute set of (string or signed integer or boolean or list of string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  CopyArrivalDate = "yes";
  Create = "both";
  MaxMessages = 10000;
  MaxSize = "1m";
}
```

**Declared in:** [home-manager/modules/programs/mbsync](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mbsync)

## `accounts.email.accounts.<name>.mbsync.groups.<name>.channels.<name>.farPattern`

IMAP4 patterns for which mailboxes on the remote mail server to sync. If `Patterns` are specified, `farPattern` is interpreted as a prefix which is not matched against the patterns, and is not affected by mailbox list overrides.

If this is left as the default, then mbsync will default to the pattern `INBOX`.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"[Gmail]/Sent Mail"
```

**Declared in:** [home-manager/modules/programs/mbsync](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mbsync)

## `accounts.email.accounts.<name>.mbsync.groups.<name>.channels.<name>.name`

The unique name for THIS channel in THIS group. The group will refer to this channel by this name.

In addition, you can manually sync just this channel by specifying this name to mbsync on the command line.

**Type:** `string` (read only)

**Default:**

```nix
"‹name›"
```

**Declared in:** [home-manager/modules/programs/mbsync](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mbsync)

## `accounts.email.accounts.<name>.mbsync.groups.<name>.channels.<name>.nearPattern`

Name for where mail coming from the remote (far) mail server will end up locally. The mailbox specified by the far pattern will be placed in this directory.

If this is left as the default, then mbsync will default to the pattern `INBOX`.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"Sent"
```

**Declared in:** [home-manager/modules/programs/mbsync](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mbsync)

## `accounts.email.accounts.<name>.mbsync.groups.<name>.channels.<name>.patterns`

Instead of synchronizing *just* the mailboxes that match the `farPattern`, use it as a prefix which is not matched against the patterns, and is not affected by mailbox list overrides.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "INBOX"
]
```

**Declared in:** [home-manager/modules/programs/mbsync](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mbsync)

## `accounts.email.accounts.<name>.mbsync.groups.<name>.name`

The name of this group for this account. These names are different than some others, because they will hide channel names that are the same.

**Type:** `string` (read only)

**Default:**

```nix
"‹name›"
```

**Declared in:** [home-manager/modules/programs/mbsync](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mbsync)

## `accounts.email.accounts.<name>.mbsync.patterns`

Pattern of mailboxes to synchronize.

**Type:** `list of string`

**Default:**

```nix
[
  "*"
]
```

**Declared in:** [home-manager/modules/programs/mbsync](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mbsync)

## `accounts.email.accounts.<name>.mbsync.remove`

Propagate mailbox deletions to the given mail store.

**Type:** `one of "none", "maildir", "imap", "both"`

**Default:**

```nix
"none"
```

**Example:**

```nix
"imap"
```

**Declared in:** [home-manager/modules/programs/mbsync](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mbsync)

## `accounts.email.accounts.<name>.mbsync.subFolders`

The on-disk folder naming style. This option has no effect when `flatten` is used.

**Type:** `one of "Verbatim", "Maildir++", "Legacy"`

**Default:**

```nix
"Verbatim"
```

**Example:**

```nix
"Maildir++"
```

**Declared in:** [home-manager/modules/programs/mbsync](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mbsync)
