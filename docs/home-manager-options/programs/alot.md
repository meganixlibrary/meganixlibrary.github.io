---
title: "programs.alot"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/alot.html"
license: "MIT"
options: 17
---

# programs.alot

## `programs.alot.enable`

Whether to enable the Alot mail user agent. Alot uses the Notmuch email system and will therefore be automatically enabled for each email account that is managed by Notmuch.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/alot](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/alot)

## `programs.alot.package`

The alot package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.alot
```

**Declared in:** [home-manager/modules/programs/alot](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/alot)

## `programs.alot.bindings`

Keybindings.

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/alot](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/alot)

## `programs.alot.bindings.bufferlist`

Bufferlist mode keybindings.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/alot](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/alot)

## `programs.alot.bindings.envelope`

Envelope mode keybindings.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/alot](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/alot)

## `programs.alot.bindings.global`

Global keybindings.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/alot](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/alot)

## `programs.alot.bindings.search`

Search mode keybindings.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/alot](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/alot)

## `programs.alot.bindings.taglist`

Taglist mode keybindings.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/alot](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/alot)

## `programs.alot.bindings.thread`

Thread mode keybindings.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/alot](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/alot)

## `programs.alot.extraConfig`

Extra lines added to alot configuration file.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [home-manager/modules/programs/alot](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/alot)

## `programs.alot.hooks`

Content of the hooks file.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [home-manager/modules/programs/alot](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/alot)

## `programs.alot.settings`

Configuration options added to alot configuration file.

**Type:** `attribute set of (string or signed integer or boolean or floating point number)`

**Default:**

```nix
{
  auto_remove_unread = true;
  handle_mouse = true;
  initial_command = "search tag:inbox AND NOT tag:killed";
  prefer_plaintext = true;
}
```

**Example:**

```nix
{
  ask_subject = false;
  auto_remove_unread = true;
  thread_indent_replies = 2;
}
```

**Declared in:** [home-manager/modules/programs/alot](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/alot)

## `programs.alot.tags`

How to display the tags.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/alot](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/alot)

## `programs.alot.tags.<name>.focus`

How to display the tag when focused.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/alot](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/alot)

## `programs.alot.tags.<name>.normal`

How to display the tag when unfocused. See <https://alot.readthedocs.io/en/latest/configuration/theming.html#tagstring-formatting>.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"'','', 'white','light red', 'white','#d66'"
```

**Declared in:** [home-manager/modules/programs/alot](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/alot)

## `programs.alot.tags.<name>.translated`

Fixed string representation for this tag. The tag can be hidden from view, if the key translated is set to `""`, the empty string.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/alot](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/alot)

## `programs.alot.tags.<name>.translation`

A pair of strings that define a regular substitution to compute the string representation on the fly using `re.sub`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/alot](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/alot)
