---
title: "programs.firefoxpwa"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/firefoxpwa.html"
license: "MIT"
options: 14
---

# programs.firefoxpwa

## `programs.firefoxpwa.enable`

Whether to enable Progressive Web Apps for Firefox.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/firefoxpwa.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/firefoxpwa.nix)

## `programs.firefoxpwa.package`

The firefoxpwa package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.firefoxpwa
```

**Declared in:** [home-manager/modules/programs/firefoxpwa.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/firefoxpwa.nix)

## `programs.firefoxpwa.profiles`

Attribute set of profile options. The keys of that attribute set consist of ULIDs. A ULID is made of 26 characters, each of which is one of '0123456789ABCDEFGHJKMNPQRSTVWXYZ' (Excluding I, L, O and U). See <https://github.com/ulid/spec?tab=readme-ov-file#canonical-string-representation>.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "0123456789ABCDEFGHJKMNPQRSTVWXYZ".sites."ZYXWVTSRQPNMKJHGFEDCBA9876543210" = {
    name = "MDN Web Docs";
    url = "https://developer.mozilla.org/";
    manifestUrl = "https://developer.mozilla.org/manifest.f42880861b394dd4dc9b.json";
    desktopEntry.icon = pkgs.fetchurl {
      url = "https://developer.mozilla.org/favicon-192x192.png";
      sha256 = "0p8zgf2ba48l2pq1gjcffwzmd9kfmj9qc0v7zpwf2qd54fndifxr";
    };
  };
}
```

**Declared in:** [home-manager/modules/programs/firefoxpwa.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/firefoxpwa.nix)

## `programs.firefoxpwa.profiles.<name>.name`

Name of the profile.

**Type:** `string`

**Default:**

```nix
"‹name›"
```

**Declared in:** [home-manager/modules/programs/firefoxpwa.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/firefoxpwa.nix)

## `programs.firefoxpwa.profiles.<name>.settings`

Settings for this profile. See <https://github.com/filips123/PWAsForFirefox/blob/cb4fc76873cc51129d9290754768e6a340c521b2/native/src/components/profile.rs#L13-L34> for a list of available options.

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/firefoxpwa.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/firefoxpwa.nix)

## `programs.firefoxpwa.profiles.<name>.sites`

Attribute set of site options for this profile. The keys of that attribute set consist of ULIDs. A ULID is made of 26 characters, each of which is one of '0123456789ABCDEFGHJKMNPQRSTVWXYZ' (Excluding I, L, O and U). See <https://github.com/ulid/spec?tab=readme-ov-file#canonical-string-representation>. Site ULIDs must be unique across profiles.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/firefoxpwa.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/firefoxpwa.nix)

## `programs.firefoxpwa.profiles.<name>.sites.<name>.desktopEntry.enable`

Whether to enable the desktop entry for this site.

**Type:** `boolean`

**Default:**

```nix
"true if host platform is Linux"
```

**Declared in:** [home-manager/modules/programs/firefoxpwa.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/firefoxpwa.nix)

## `programs.firefoxpwa.profiles.<name>.sites.<name>.desktopEntry.categories`

Categories in which the entry should be shown in a menu.

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/firefoxpwa.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/firefoxpwa.nix)

## `programs.firefoxpwa.profiles.<name>.sites.<name>.desktopEntry.icon`

Icon to display in file manager, menus, etc.

**Type:** `null or string or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
pkgs.fetchurl {
  url = "https://developer.mozilla.org/favicon-192x192.png";
  sha256 = "0p8zgf2ba48l2pq1gjcffwzmd9kfmj9qc0v7zpwf2qd54fndifxr";
}
```

**Declared in:** [home-manager/modules/programs/firefoxpwa.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/firefoxpwa.nix)

## `programs.firefoxpwa.profiles.<name>.sites.<name>.manifestUrl`

URL of the site's web app manifest. Omit or set to `null` when installing a non-PWA website.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"https://developer.mozilla.org/manifest.f42880861b394dd4dc9b.json"
```

**Declared in:** [home-manager/modules/programs/firefoxpwa.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/firefoxpwa.nix)

## `programs.firefoxpwa.profiles.<name>.sites.<name>.name`

Name of the site.

**Type:** `string`

**Default:**

```nix
"‹name›"
```

**Example:**

```nix
"MDN Web Docs"
```

**Declared in:** [home-manager/modules/programs/firefoxpwa.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/firefoxpwa.nix)

## `programs.firefoxpwa.profiles.<name>.sites.<name>.settings`

Settings for this site. See <https://github.com/filips123/PWAsForFirefox/blob/cb4fc76873cc51129d9290754768e6a340c521b2/native/src/components/site.rs#L98-L115> for a list of available options.

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  config = {
    manifest_url = "https://developer.mozilla.org/manifest.f42880861b394dd4dc9b.json";
  };
}
```

**Declared in:** [home-manager/modules/programs/firefoxpwa.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/firefoxpwa.nix)

## `programs.firefoxpwa.profiles.<name>.sites.<name>.url`

Start URL of the site.

**Type:** `string`

**Example:**

```nix
"https://developer.mozilla.org/"
```

**Declared in:** [home-manager/modules/programs/firefoxpwa.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/firefoxpwa.nix)

## `programs.firefoxpwa.settings`

Settings to be written to the configuration file. See <https://github.com/filips123/PWAsForFirefox/blob/cb4fc76873cc51129d9290754768e6a340c521b2/native/src/storage.rs#L61-L77> for a list of available options.

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/firefoxpwa.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/firefoxpwa.nix)
