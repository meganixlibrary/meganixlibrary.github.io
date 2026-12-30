---
title: "programs.keychain"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/keychain.html"
license: "MIT"
options: 9
---

# programs.keychain

## `programs.keychain.enable`

Whether to enable keychain.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/keychain.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/keychain.nix)

## `programs.keychain.enableBashIntegration`

Whether to enable Bash integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableBashIntegration`](../home.md#homeshellenablebashintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/keychain.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/keychain.nix)

## `programs.keychain.enableFishIntegration`

Whether to enable Fish integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableFishIntegration`](../home.md#homeshellenablefishintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/keychain.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/keychain.nix)

## `programs.keychain.enableNushellIntegration`

Whether to enable Nushell integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableNushellIntegration`](../home.md#homeshellenablenushellintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/keychain.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/keychain.nix)

## `programs.keychain.enableXsessionIntegration`

Whether to run keychain from your `~/.xsession`.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/keychain.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/keychain.nix)

## `programs.keychain.enableZshIntegration`

Whether to enable Zsh integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableZshIntegration`](../home.md#homeshellenablezshintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/keychain.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/keychain.nix)

## `programs.keychain.package`

The keychain package to use.

**Type:** `package`

**Default:**

```nix
pkgs.keychain
```

**Declared in:** [home-manager/modules/programs/keychain.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/keychain.nix)

## `programs.keychain.extraFlags`

Extra flags to pass to keychain.

**Type:** `list of string`

**Default:**

```nix
[
  "--quiet"
]
```

**Declared in:** [home-manager/modules/programs/keychain.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/keychain.nix)

## `programs.keychain.keys`

Keys to add to keychain.

**Type:** `list of string`

**Default:**

```nix
[
  "id_rsa"
]
```

**Declared in:** [home-manager/modules/programs/keychain.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/keychain.nix)
