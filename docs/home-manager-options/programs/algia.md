---
title: "programs.algia"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/algia.html"
license: "MIT"
options: 4
---

# programs.algia

## `programs.algia.enable`

Whether to enable algia.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/algia.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/algia.nix)

## `programs.algia.package`

The algia package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.algia
```

**Declared in:** [home-manager/modules/programs/algia.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/algia.nix)

## `programs.algia.mutableSettings`

Merge declarative settings into a writable configuration file during activation, preserving settings and credentials written by the application. Declarative values take precedence; removing a setting from Nix does not remove it from the existing file. Arrays are replaced, except that `followList` entries are combined and deduplicated.

Formatting is not preserved. Keep secrets out of `settings`, since its values are still copied to the world-readable Nix store. New files have mode 0600; existing files retain their permissions.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/algia.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/algia.nix)

## `programs.algia.settings`

Configuration settings for algia. All the available options can be found here: <https://github.com/mattn/algia?tab=readme-ov-file#configuration>

The generated `config.json` is written to the world-readable Nix store, so other local users can read a `privatekey` set here. If you need to set a private key, consider leaving this option empty and managing `config.json` outside Home Manager, or enable `mutableSettings` and add the key to the writable file yourself; the merge keeps it.

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  relays = {
    "wss://relay-jp.nostr.wirednet.jp" = {
      read = true;
      search = false;
      write = true;
    };
  };
}
```

**Declared in:** [home-manager/modules/programs/algia.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/algia.nix)
