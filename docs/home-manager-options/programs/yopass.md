---
title: "programs.yopass"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/yopass.html"
license: "MIT"
options: 3
---

# programs.yopass

## `programs.yopass.enable`

Whether to enable Yopass, a tool for sharing secrets and files securely.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/yopass.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/yopass.nix)

## `programs.yopass.package`

The yopass package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.yopass
```

**Declared in:** [home-manager/modules/programs/yopass.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/yopass.nix)

## `programs.yopass.settings`

Configuration written to `$XDG_CONFIG_HOME/yopass/defaults.yml`.

See the [CLI documentation](https://yopass.se/docs/cli) for the full list of available settings (`api`, `api-token`, `url`, `one-time`, `expiration`).

**Type:** `attribute set of (boolean or signed integer or string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  api = "https://api.example.com";
  expiration = "1d";
  one-time = false;
  url = "https://example.com";
}
```

**Declared in:** [home-manager/modules/programs/yopass.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/yopass.nix)
