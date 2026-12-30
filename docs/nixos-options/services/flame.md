---
title: "services.flame"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.flame"
license: "MIT"
options: 21
---

# services.flame

## `services.flame.enable`

Whether to enable Flame, a self-hosted startpage for your server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/flame.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/flame.nix)

## `services.flame.package`

The flame package to use.

**Type:** `package`

**Default:**

```nix
pkgs.flame
```

**Declared in:** [nixos/modules/services/web-apps/flame.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/flame.nix)

## `services.flame.apps`

Applications shown on the dashboard. When non-empty, this fully replaces the contents of Flame's `apps` table on every service start — any apps added through the web UI will not persist across restarts.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    name = "Router";
    url = "http://192.168.1.1";
  }
]
```

**Declared in:** [nixos/modules/services/web-apps/flame.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/flame.nix)

## `services.flame.apps.*.description`

Short description shown for the app.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/web-apps/flame.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/flame.nix)

## `services.flame.apps.*.icon`

Icon name or URL for the app.

**Type:** `string`

**Default:**

```nix
"cancel"
```

**Declared in:** [nixos/modules/services/web-apps/flame.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/flame.nix)

## `services.flame.apps.*.isPinned`

Whether the app is pinned by default.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/flame.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/flame.nix)

## `services.flame.apps.*.name`

Name of the app.

**Type:** `string`

**Declared in:** [nixos/modules/services/web-apps/flame.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/flame.nix)

## `services.flame.apps.*.url`

URL of the app.

**Type:** `string`

**Declared in:** [nixos/modules/services/web-apps/flame.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/flame.nix)

## `services.flame.categories`

Bookmark categories and their bookmarks. When non-empty, this fully replaces the contents of Flame's `categories` and `bookmarks` tables on every service start — any bookmarks added through the web UI will not persist across restarts.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    bookmarks = [
      {
        name = "GitHub";
        url = "https://github.com";
      }
    ];
    name = "Dev";
  }
]
```

**Declared in:** [nixos/modules/services/web-apps/flame.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/flame.nix)

## `services.flame.categories.*.bookmarks`

Bookmarks belonging to this category.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/web-apps/flame.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/flame.nix)

## `services.flame.categories.*.bookmarks.*.icon`

Icon name or URL for the bookmark.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/web-apps/flame.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/flame.nix)

## `services.flame.categories.*.bookmarks.*.name`

Name of the bookmark.

**Type:** `string`

**Declared in:** [nixos/modules/services/web-apps/flame.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/flame.nix)

## `services.flame.categories.*.bookmarks.*.url`

URL of the bookmark.

**Type:** `string`

**Declared in:** [nixos/modules/services/web-apps/flame.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/flame.nix)

## `services.flame.categories.*.isPinned`

Whether the category is pinned by default.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/flame.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/flame.nix)

## `services.flame.categories.*.name`

Name of the bookmark category.

**Type:** `string`

**Declared in:** [nixos/modules/services/web-apps/flame.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/flame.nix)

## `services.flame.customCSS`

Custom CSS injected into Flame's UI, written to `public/flame.css` on every service start. Can also be used to define a fully custom theme via CSS custom properties — see [Flame's Custom CSS wiki page](https://github.com/pawelmalak/flame/wiki/Custom-CSS).

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  .Home_SettingsButton__Qvn8C {
    border-radius: 0 !important;
  }
''
```

**Declared in:** [nixos/modules/services/web-apps/flame.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/flame.nix)

## `services.flame.openFirewall`

Whether to open the firewall for the port used by Flame.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/flame.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/flame.nix)

## `services.flame.passwordFile`

Path to a file containing the password to log in to Flame's settings panel. This is the recommended option as it avoids storing the password in the Nix store. Compatible with sops-nix and agenix.

**Type:** `absolute path`

**Example:**

```nix
"/run/secrets/flame-password"
```

**Declared in:** [nixos/modules/services/web-apps/flame.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/flame.nix)

## `services.flame.port`

Port on which to serve the Flame web interface.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
5005
```

**Declared in:** [nixos/modules/services/web-apps/flame.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/flame.nix)

## `services.flame.settings`

Flame settings, written to Flame's settings JSON on every service start. Accepts any key Flame's settings API supports; see [Flame's source](https://github.com/pawelmalak/flame/blob/master/client/src/context/context.js) for the current schema, since Flame does not publish separate settings documentation.

`greetingsSchema`, `daySchema`, and `monthSchema` accept either a list of strings or a single semicolon-separated string.

**Type:** `open submodule of (JSON value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  customTitle = "My Dashboard";
  hideHeader = true;
  lat = 52.52;
  long = 13.405;
}
```

**Declared in:** [nixos/modules/services/web-apps/flame.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/flame.nix)

## `services.flame.settings.weatherApiKeyFile`

Path to a file containing the API key obtained from https://www.weatherapi.com used for Flame's weather widget. Compatible with sops-nix and agenix.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/flame-weather-api-key"
```

**Declared in:** [nixos/modules/services/web-apps/flame.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/flame.nix)
