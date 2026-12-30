---
title: "programs.git-credential-keepassxc"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/git-credential-keepassxc.html"
license: "MIT"
options: 7
---

# programs.git-credential-keepassxc

## `programs.git-credential-keepassxc.enable`

Whether to enable `git-credential-keepassxc`..

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/git-credential-keepassxc.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/git-credential-keepassxc.nix)

## `programs.git-credential-keepassxc.package`

The git-credential-keepassxc package to use.

**Type:** `package`

**Default:**

```nix
pkgs.git-credential-keepassxc
```

**Declared in:** [home-manager/modules/programs/git-credential-keepassxc.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/git-credential-keepassxc.nix)

## `programs.git-credential-keepassxc.groups`

The KeePassXC groups used for storing and fetching of credentials. By default, the groups created by `git-credential-keepassxc configure [--group <GROUP>]` are used.

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Example:**

```nix
"Git"
```

**Declared in:** [home-manager/modules/programs/git-credential-keepassxc.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/git-credential-keepassxc.nix)

## `programs.git-credential-keepassxc.hosts`

Hosts for which `git-credential-keepassxc` is enabled.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "https://github.com"
]
```

**Declared in:** [home-manager/modules/programs/git-credential-keepassxc.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/git-credential-keepassxc.nix)

## `programs.git-credential-keepassxc.unlock.enable`

Whether to enable prompting KeePassXC to unlock a locked database.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/git-credential-keepassxc.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/git-credential-keepassxc.nix)

## `programs.git-credential-keepassxc.unlock.interval`

Delay between unlock checks in milliseconds. If `null`, `git-credential-keepassxc` uses its default of 1000.

**Type:** `null or (unsigned integer, meaning >=0)`

**Default:**

```nix
null
```

**Example:**

```nix
1000
```

**Declared in:** [home-manager/modules/programs/git-credential-keepassxc.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/git-credential-keepassxc.nix)

## `programs.git-credential-keepassxc.unlock.retries`

Number of times to check whether the database has been unlocked. `0` keeps waiting until it is unlocked.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
0
```

**Example:**

```nix
3
```

**Declared in:** [home-manager/modules/programs/git-credential-keepassxc.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/git-credential-keepassxc.nix)
