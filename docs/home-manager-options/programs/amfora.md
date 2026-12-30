---
title: "programs.amfora"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/amfora.html"
license: "MIT"
options: 4
---

# programs.amfora

## `programs.amfora.enable`

Whether to enable amfora.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/amfora.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/amfora.nix)

## `programs.amfora.package`

The amfora package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.amfora
```

**Declared in:** [home-manager/modules/programs/amfora.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/amfora.nix)

## `programs.amfora.bookmarks`

Bookmarks file for amfora. It's highly recommended that you edit this file through the program itself, and then look at \$XDG_DATA_HOME/amfora/bookmarks.xml

**Type:** `string or absolute path`

**Default:**

```nix
""
```

**Example:**

```nix
''
  <?xml version="1.0" encoding="UTF-8"?>
  <!DOCTYPE xbel
    PUBLIC "+//IDN python.org//DTD XML Bookmark Exchange Language 1.1//EN//XML"
           "http://www.python.org/topics/xml/dtds/xbel-1.1.dtd">
  <xbel version="1.1">
      <bookmark href="gemini://example.com/">
          <title>Example Bookmark</title>
      </bookmark>
  </xbel>
''
```

**Declared in:** [home-manager/modules/programs/amfora.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/amfora.nix)

## `programs.amfora.settings`

Configuration settings for amfora. All available options can be found here: <https://github.com/makew0rld/amfora/blob/master/default-config.toml>.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  a-general = {
    ansi = true;
    auto_redirect = false;
    bullets = true;
    color = true;
    highlight_code = true;
    highlight_style = "monokai";
    home = "gemini://geminiprotocol.net";
    http = "default";
    search = "gemini://geminispace.info/search";
  };
}
```

**Declared in:** [home-manager/modules/programs/amfora.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/amfora.nix)
