---
title: "programs.neomutt"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/neomutt.html"
license: "MIT"
options: 25
---

# programs.neomutt

## `programs.neomutt.enable`

Whether to enable the NeoMutt mail client.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/neomutt](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/neomutt)

## `programs.neomutt.package`

The neomutt package to use.

**Type:** `package`

**Default:**

```nix
pkgs.neomutt
```

**Declared in:** [home-manager/modules/programs/neomutt](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/neomutt)

## `programs.neomutt.binds`

List of keybindings.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Declared in:** [home-manager/modules/programs/neomutt](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/neomutt)

## `programs.neomutt.binds.*.action`

Specify the action to take.

**Type:** `string`

**Example:**

```nix
"<enter-command>toggle sidebar_visible<enter><refresh>"
```

**Declared in:** [home-manager/modules/programs/neomutt](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/neomutt)

## `programs.neomutt.binds.*.key`

The key to bind.

If you want to bind '\Cp' for example, which would be Ctrl + 'p', you need to escape twice: '\Cp'!

**Type:** `string`

**Example:**

```nix
"<left>"
```

**Declared in:** [home-manager/modules/programs/neomutt](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/neomutt)

## `programs.neomutt.binds.*.map`

Select the menu to bind the command to.

**Type:** `list of (one of "alias", "attach", "browser", "compose", "editor", "generic", "index", "mix", "pager", "pgp", "postpone", "query", "smime")`

**Default:**

```nix
[
  "index"
]
```

**Declared in:** [home-manager/modules/programs/neomutt](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/neomutt)

## `programs.neomutt.changeFolderWhenSourcingAccount`

Whether to enable changing the folder when sourcing an account.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/neomutt](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/neomutt)

## `programs.neomutt.checkStatsInterval`

Enable and set the interval of automatic mail check.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Example:**

```nix
60
```

**Declared in:** [home-manager/modules/programs/neomutt](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/neomutt)

## `programs.neomutt.editor`

Select the editor used for writing mail.

**Type:** `string`

**Default:**

```nix
"$EDITOR"
```

**Declared in:** [home-manager/modules/programs/neomutt](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/neomutt)

## `programs.neomutt.extraConfig`

Extra configuration appended to the end.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [home-manager/modules/programs/neomutt](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/neomutt)

## `programs.neomutt.macros`

List of macros.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Declared in:** [home-manager/modules/programs/neomutt](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/neomutt)

## `programs.neomutt.macros.*.action`

Specify the action to take.

**Type:** `string`

**Example:**

```nix
"<enter-command>toggle sidebar_visible<enter><refresh>"
```

**Declared in:** [home-manager/modules/programs/neomutt](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/neomutt)

## `programs.neomutt.macros.*.description`

Description of the macro, shown in the help screen.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"Go to the archive"
```

**Declared in:** [home-manager/modules/programs/neomutt](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/neomutt)

## `programs.neomutt.macros.*.key`

The key to bind.

If you want to bind '\Cp' for example, which would be Ctrl + 'p', you need to escape twice: '\Cp'!

**Type:** `string`

**Example:**

```nix
"<left>"
```

**Declared in:** [home-manager/modules/programs/neomutt](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/neomutt)

## `programs.neomutt.macros.*.map`

Select the menu to bind the command to.

**Type:** `list of (one of "alias", "attach", "browser", "compose", "editor", "generic", "index", "mix", "pager", "pgp", "postpone", "query", "smime")`

**Default:**

```nix
[
  "index"
]
```

**Declared in:** [home-manager/modules/programs/neomutt](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/neomutt)

## `programs.neomutt.settings`

Extra configuration appended to the end.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/neomutt](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/neomutt)

## `programs.neomutt.sidebar`

Options related to the sidebar.

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/neomutt](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/neomutt)

## `programs.neomutt.sidebar.enable`

Whether to enable sidebar support.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/neomutt](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/neomutt)

## `programs.neomutt.sidebar.format`

Sidebar format. Check neomutt documentation for details.

**Type:** `string`

**Default:**

```nix
"%D%?F? [%F]?%* %?N?%N/?%S"
```

**Declared in:** [home-manager/modules/programs/neomutt](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/neomutt)

## `programs.neomutt.sidebar.shortPath`

By default sidebar shows the full path of the mailbox, but with this enabled only the relative name is shown.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/neomutt](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/neomutt)

## `programs.neomutt.sidebar.width`

Width of the sidebar

**Type:** `signed integer`

**Default:**

```nix
22
```

**Declared in:** [home-manager/modules/programs/neomutt](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/neomutt)

## `programs.neomutt.sort`

Sorting method on messages.

**Type:** `one of "date", "date-received", "from", "mailbox-order", "score", "size", "spam", "subject", "threads", "to", "reverse-date", "reverse-date-received", "reverse-from", "reverse-mailbox-order", "reverse-score", "reverse-size", "reverse-spam", "reverse-subject", "reverse-threads", "reverse-to", "last-date", "last-date-received", "last-from", "last-mailbox-order", "last-score", "last-size", "last-spam", "last-subject", "last-threads", "last-to", "reverse-last-date", "reverse-last-date-received", "reverse-last-from", "reverse-last-mailbox-order", "reverse-last-score", "reverse-last-size", "reverse-last-spam", "reverse-last-subject", "reverse-last-threads", "reverse-last-to"`

**Default:**

```nix
"threads"
```

**Declared in:** [home-manager/modules/programs/neomutt](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/neomutt)

## `programs.neomutt.sourcePrimaryAccount`

Whether to enable source the primary account by default.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/neomutt](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/neomutt)

## `programs.neomutt.unmailboxes`

Set `unmailboxes *` at the start of account configurations. It removes previous sidebar mailboxes when sourcing an account configuration.

See <http://www.mutt.org/doc/manual/#mailboxes> for more information.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/neomutt](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/neomutt)

## `programs.neomutt.vimKeys`

Enable vim-like bindings.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/neomutt](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/neomutt)
