---
title: "programs.nom"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/nom.html"
license: "MIT"
options: 3
---

# programs.nom

## `programs.nom.enable`

Whether to enable nom a terminal, rss feed reader..

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/nom.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/nom.nix)

## `programs.nom.package`

The nom package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.nom
```

**Declared in:** [home-manager/modules/programs/nom.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/nom.nix)

## `programs.nom.settings`

Settings for nom including themes, rss feeds, and openers for specific url regexes.

Options are listed on the github: <https://github.com/guyfedwards/nom>.

**Type:** `attribute set of anything`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  autoread = true;
  feeds = [
    {
      name = "Jeff Geerling";
      url = "https://www.youtube.com/feeds/videos.xml?channel_id=UCR-DXc1voovS8nhAvccRZhg";
    }
  ];
  openers = [
    {
      cmd = "mpv %s";
      regex = "youtube";
    }
  ];
  ordering = "desc";
  showread = false;
  theme = {
    glamour = "dark";
  };
}
```

**Declared in:** [home-manager/modules/programs/nom.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/nom.nix)
