---
title: "programs.alistral"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/alistral.html"
license: "MIT"
options: 4
---

# programs.alistral

## `programs.alistral.enable`

Whether to enable alistral.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/alistral.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/alistral.nix)

## `programs.alistral.package`

The alistral package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.alistral
```

**Declared in:** [home-manager/modules/programs/alistral.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/alistral.nix)

## `programs.alistral.mutableSettings`

Merge declarative settings into a writable configuration file during activation, preserving settings and credentials written by the application. Declarative values take precedence; removing a setting from Nix does not remove it from the existing file. Arrays are replaced.

Formatting is not preserved. Keep secrets out of `settings`, since its values are still copied to the world-readable Nix store. New files have mode 0600; existing files retain their permissions.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/alistral.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/alistral.nix)

## `programs.alistral.settings`

Configuration settings for alistral. You can see the details here: <https://rustynova016.github.io/Alistral/schemas/config/>.

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  default_user = "spanish_inquisition";
  listenbrainz_domain = "api.listenbrainz.org";
  musicbrainz_server = {
    authority = "musicbrainz.org";
    use_https = true;
  };
}
```

**Declared in:** [home-manager/modules/programs/alistral.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/alistral.nix)
