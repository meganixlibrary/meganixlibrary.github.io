---
title: "services.pinnwand"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.pinnwand"
license: "MIT"
options: 7
---

# services.pinnwand

## `services.pinnwand.enable`

Whether to enable Pinnwand, a pastebin.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/pinnwand.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/pinnwand.nix)

## `services.pinnwand.port`

The port to listen on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8000
```

**Declared in:** [nixos/modules/services/misc/pinnwand.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/pinnwand.nix)

## `services.pinnwand.settings`

Your `pinnwand.toml` as a Nix attribute set. Look up possible options in the [documentation](https://pinnwand.readthedocs.io/en/v1.6.1/configuration.html).

**Type:** `open submodule of (TOML value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/misc/pinnwand.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/pinnwand.nix)

## `services.pinnwand.settings.database_uri`

Database URI compatible with [SQLAlchemy](https://docs.sqlalchemy.org/en/14/core/engines.html#database-urls).

Additional packages may need to be introduced into the environment for certain databases.

**Type:** `string`

**Default:**

```nix
"sqlite:////var/lib/pinnwand/pinnwand.db"
```

**Example:**

```nix
"sqlite:///:memory"
```

**Declared in:** [nixos/modules/services/misc/pinnwand.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/pinnwand.nix)

## `services.pinnwand.settings.footer`

The footer in raw HTML.

**Type:** `string`

**Default:**

```nix
''
  View <a href="//github.com/supakeen/pinnwand" target="_BLANK">source code</a>, the <a href="/removal">removal</a> or <a href="/expiry">expiry</a> stories, or read the <a href="/about">about</a> page.
''
```

**Declared in:** [nixos/modules/services/misc/pinnwand.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/pinnwand.nix)

## `services.pinnwand.settings.paste_help`

Raw HTML help text shown in the header area.

**Type:** `string`

**Default:**

```nix
''
  <p>Welcome to pinnwand, this site is a pastebin. It allows you to share code with others. If you write code in the text area below and press the paste button you will be given a link you can share with others so they can view your code as well.</p><p>People with the link can view your pasted code, only you can remove your paste and it expires automatically. Note that anyone could guess the URI to your paste so don't rely on it being private.</p>
''
```

**Declared in:** [nixos/modules/services/misc/pinnwand.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/pinnwand.nix)

## `services.pinnwand.settings.paste_size`

Maximum size of a paste in bytes.

**Type:** `positive integer, meaning >0`

**Default:**

```nix
262144
```

**Example:**

```nix
524288
```

**Declared in:** [nixos/modules/services/misc/pinnwand.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/pinnwand.nix)
