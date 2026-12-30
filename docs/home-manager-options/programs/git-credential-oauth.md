---
title: "programs.git-credential-oauth"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/git-credential-oauth.html"
license: "MIT"
options: 3
---

# programs.git-credential-oauth

## `programs.git-credential-oauth.enable`

Whether to enable Git authentication handler for OAuth.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/git-credential-oauth.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/git-credential-oauth.nix)

## `programs.git-credential-oauth.package`

The git-credential-oauth package to use.

**Type:** `package`

**Default:**

```nix
pkgs.git-credential-oauth
```

**Declared in:** [home-manager/modules/programs/git-credential-oauth.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/git-credential-oauth.nix)

## `programs.git-credential-oauth.extraFlags`

Extra command-line arguments passed to git-credential-oauth.

For valid arguments, see `git-credential-oauth(1)`.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "-device"
]
```

**Declared in:** [home-manager/modules/programs/git-credential-oauth.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/git-credential-oauth.nix)
