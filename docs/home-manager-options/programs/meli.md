---
title: "programs.meli"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/meli.html"
license: "MIT"
options: 4
---

# programs.meli

## `programs.meli.enable`

Whether to enable meli email client.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/meli.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/meli.nix)

## `programs.meli.package`

The meli package to use.

**Type:** `package`

**Default:**

```nix
pkgs.meli
```

**Declared in:** [home-manager/modules/programs/meli.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/meli.nix)

## `programs.meli.includes`

Paths of the various meli configuration files to include.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [home-manager/modules/programs/meli.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/meli.nix)

## `programs.meli.settings`

Meli Configuration

**Type:** `open submodule of (TOML value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
shortcuts = {
contact-list = {
            create_contact = "c";
            edit_contact = "m";
          };
general = {
  edit = "m";
  scroll_up = "e";
  scroll_down = "n";
};
composing = {
  edit = "m";
  scroll_up = "e";
  scroll_down = "n";
};
listing = {
  new_mail = "t";
  set_seen = "s";
};
pager = {
            scroll_up = "e";
            scroll_down = "n";
};

}
}
```

**Declared in:** [home-manager/modules/programs/meli.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/meli.nix)
