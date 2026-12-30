---
title: "programs.mbsync"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/mbsync.html"
license: "MIT"
options: 4
---

# programs.mbsync

## `programs.mbsync.enable`

Whether to enable mbsync IMAP4 and Maildir mailbox synchronizer.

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

## `programs.mbsync.package`

The isync package to use.

**Type:** `package`

**Default:**

```nix
pkgs.isync
```

**Declared in:** [home-manager/modules/programs/mbsync](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mbsync)

## `programs.mbsync.extraConfig`

Extra configuration lines to add to the mbsync configuration.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [home-manager/modules/programs/mbsync](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mbsync)

## `programs.mbsync.groups`

Definition of groups.

**Type:** `attribute set of attribute set of list of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  inboxes = {
    account1 = [
      "Inbox"
    ];
    account2 = [
      "Inbox"
    ];
  };
}
```

**Declared in:** [home-manager/modules/programs/mbsync](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mbsync)
