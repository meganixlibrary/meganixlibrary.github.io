---
title: "programs.notmuch"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/notmuch.html"
license: "MIT"
options: 6
---

# programs.notmuch

## `programs.notmuch.enable`

Whether to enable Notmuch mail indexer.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/notmuch](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/notmuch)

## `programs.notmuch.package`

The notmuch package to use.

**Type:** `package`

**Default:**

```nix
pkgs.notmuch
```

**Declared in:** [home-manager/modules/programs/notmuch](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/notmuch)

## `programs.notmuch.hooks.postInsert`

Bash statements run after a message has been inserted into the database and initial tags have been applied.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [home-manager/modules/programs/notmuch](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/notmuch)

## `programs.notmuch.hooks.postNew`

Bash statements run after new messages have been imported into the database and initial tags have been applied.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  notmuch tag +nixos -- tag:new and from:nixos1@discoursemail.com
''
```

**Declared in:** [home-manager/modules/programs/notmuch](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/notmuch)

## `programs.notmuch.hooks.preNew`

Bash statements run before scanning or importing new messages into the database.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
"mbsync --all"
```

**Declared in:** [home-manager/modules/programs/notmuch](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/notmuch)

## `programs.notmuch.settings`

Native settings written to the notmuch configuration file. Lists are serialized as semicolon-separated values, including empty lists. Null settings and empty sections are omitted. Unset keys use notmuch's own defaults. `database.path` defaults to `accounts.email.maildirBasePath` when an email account is enabled, and notmuch-enabled email accounts supply `user` values; any definition of the same key replaces these. For `home.stateVersion` below 26.11, `database.path` has this default even without email accounts, and `search.exclude_tags` defaults to `deleted;spam`. `new.ignore`, `new.tags`, `maildir.synchronizeFlags`, `search.excludeTags`, and `extraConfig` under `programs.notmuch` are deprecated aliases into settings. Alias definitions retain their priorities and list ordering. Definitions of the same list setting concatenate unless a stronger priority replaces them. Unlike the old final `extraConfig` overlay, conflicting ordinary scalar definitions must be resolved in settings. Apply `lib.mkDefault` to individual settings, not to a whole section or the whole attribute set; section-level priorities lose to definitions Home Manager or the mbsync, lieer, and mujmap modules supply in `database`, `new`, `search`, and `user`.

See <https://notmuchmail.org/manpages/notmuch-config-1/> for available settings.

**Type:** `attribute set of attribute set of (INI atom (null, bool, int, float or string) or list of (INI atom (null, bool, int, float or string)))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  new = {
    tags = [
      "inbox"
    ];
  };
  show = {
    extra_headers = [
      "List-Id"
      "Mailing-List"
    ];
  };
}
```

**Declared in:** [home-manager/modules/programs/notmuch](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/notmuch)
