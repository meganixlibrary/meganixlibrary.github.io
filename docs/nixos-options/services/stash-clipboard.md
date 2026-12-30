---
title: "services.stash-clipboard"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.stash-clipboard"
license: "MIT"
options: 6
---

# services.stash-clipboard

## `services.stash-clipboard.enable`

Whether to enable stash, a Wayland clipboard manager.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/stash-clipboard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/stash-clipboard.nix)

## `services.stash-clipboard.package`

The stash-clipboard package to use.

**Type:** `package`

**Default:**

```nix
pkgs.stash-clipboard
```

**Declared in:** [nixos/modules/services/misc/stash-clipboard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/stash-clipboard.nix)

## `services.stash-clipboard.arguments`

A list of arguments which are passed to `stash`. For a list of available arguments, run `stash --help`.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--max-items 10"
]
```

**Declared in:** [nixos/modules/services/misc/stash-clipboard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/stash-clipboard.nix)

## `services.stash-clipboard.excludedApps`

List of application classes to exclude from the database. Entries from these apps are still copied to the clipboard, but it will never be put inside the database.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "Bitwarden"
]
```

**Declared in:** [nixos/modules/services/misc/stash-clipboard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/stash-clipboard.nix)

## `services.stash-clipboard.filterFile`

Stash can be configured to avoid storing clipboard entries that match a sensitive pattern, using a regular expression. The file set here should contain your regex pattern (no quotes).

Example regex to block common password patterns:

- (password\|secret\|api\[\_-\]?key\|token)\[=: \]+\[^\s\]+

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"/etc/stash/clipboard_filter"
```

**Declared in:** [nixos/modules/services/misc/stash-clipboard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/stash-clipboard.nix)

## `services.stash-clipboard.serviceArguments`

A list of arguments which are passed to `stash watch`. For a list of available arguments, run `stash watch --help`.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--persist"
]
```

**Declared in:** [nixos/modules/services/misc/stash-clipboard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/stash-clipboard.nix)
