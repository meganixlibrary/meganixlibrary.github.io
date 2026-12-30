---
title: "programs.khard"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/khard.html"
license: "MIT"
options: 4
---

# programs.khard

## `programs.khard.enable`

Whether to enable Khard: an address book for the Unix console.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/khard.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/khard.nix)

## `programs.khard.package`

The khard package to use.

**Type:** `package`

**Default:**

```nix
pkgs.khard
```

**Declared in:** [home-manager/modules/programs/khard.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/khard.nix)

## `programs.khard.settings`

Khard settings. See <https://khard.readthedocs.io/en/latest/#configuration> for more information.

**Type:** `open submodule of attribute set of attribute set of (boolean or string or list of string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "contact table" = {
    display = "formatted_name";
    preferred_email_address_type = [
      "pref"
      "work"
      "home"
    ];
    preferred_phone_number_type = [
      "pref"
      "cell"
      "home"
    ];
  };
  general = {
    default_action = "list";
    editor = [
      "vim"
      "-i"
      "NONE"
    ];
  };
  vcard = {
    private_objects = [
      "Jabber"
      "Skype"
      "Twitter"
    ];
  };
}
```

**Declared in:** [home-manager/modules/programs/khard.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/khard.nix)

## `programs.khard.settings.general.default_action`

The default action to execute.

**Type:** `string`

**Default:**

```nix
"list"
```

**Declared in:** [home-manager/modules/programs/khard.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/khard.nix)
