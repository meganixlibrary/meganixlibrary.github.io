---
title: "programs.mblaze"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/mblaze.html"
license: "MIT"
options: 4
---

# programs.mblaze

## `programs.mblaze.enable`

Whether to enable mblaze, unix utilities to deal with Maildir.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/mblaze](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mblaze)

## `programs.mblaze.package`

The mblaze package to use.

**Type:** `package`

**Default:**

```nix
pkgs.mblaze
```

**Declared in:** [home-manager/modules/programs/mblaze](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mblaze)

## `programs.mblaze.editor`

Editor `mcom(1)` opens drafts with, written to the `Editor:` entry of every generated profile. When left null mblaze falls back to `MBLAZE_EDITOR`, then `VISUAL`, then `EDITOR`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"nvim"
```

**Declared in:** [home-manager/modules/programs/mblaze](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mblaze)

## `programs.mblaze.settings`

Entries added to every generated profile, as documented in `mblaze-profile(5)`. An entry defined here overrides the generated one of the same name, and is in turn overridden by [`accounts.email.accounts.<name>.mblaze.settings`](../accounts/email/accounts.md#accountsemailaccountsnamemblazesettings).

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  Scan-Format = "%c%u%r %-3n %10d %17f %t %2i%s";
}
```

**Declared in:** [home-manager/modules/programs/mblaze](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mblaze)
