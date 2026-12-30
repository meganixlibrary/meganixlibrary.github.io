---
title: "programs.afew"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/afew.html"
license: "MIT"
options: 3
---

# programs.afew

## `programs.afew.enable`

Whether to enable the afew initial tagging script for Notmuch.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/afew.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/afew.nix)

## `programs.afew.package`

The afew package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.afew
```

**Declared in:** [home-manager/modules/programs/afew.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/afew.nix)

## `programs.afew.extraConfig`

Extra lines added to afew configuration file. Available configuration options are described in the afew manual: <https://afew.readthedocs.io/en/latest/configuration.html>.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
''
  [SpamFilter]
  [KillThreadsFilter]
  [ListMailsFilter]
  [ArchiveSentMailsFilter]
  [InboxFilter]
''
```

**Example:**

```nix
''
  [SpamFilter]
  
  [Filter.0]
  query = from:pointyheaded@boss.com
  tags = -new;+boss
  message = Message from above
  
  [InboxFilter]
''
```

**Declared in:** [home-manager/modules/programs/afew.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/afew.nix)
