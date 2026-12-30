---
title: "services.meme-bingo-web"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.meme-bingo-web"
license: "MIT"
options: 6
---

# services.meme-bingo-web

## `services.meme-bingo-web.enable`

Whether to enable a web app for the meme bingo, rendered entirely on the web server and made interactive with forms.

Note: The application's author suppose to run meme-bingo-web behind a reverse proxy for SSL and HTTP/3 .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/meme-bingo-web.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/meme-bingo-web.nix)

## `services.meme-bingo-web.package`

The meme-bingo-web package to use.

**Type:** `package`

**Default:**

```nix
pkgs.meme-bingo-web
```

**Declared in:** [nixos/modules/services/web-apps/meme-bingo-web.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/meme-bingo-web.nix)

## `services.meme-bingo-web.address`

The address the webserver will bind to.

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Example:**

```nix
"::"
```

**Declared in:** [nixos/modules/services/web-apps/meme-bingo-web.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/meme-bingo-web.nix)

## `services.meme-bingo-web.baseUrl`

URL to be used for the HTML \<base> element on all HTML routes.

**Type:** `string`

**Default:**

```nix
"http://localhost:41678/"
```

**Example:**

```nix
"https://bingo.example.com/"
```

**Declared in:** [nixos/modules/services/web-apps/meme-bingo-web.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/meme-bingo-web.nix)

## `services.meme-bingo-web.openFirewall`

Whether to enable Opens the specified port in the firewall. .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/meme-bingo-web.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/meme-bingo-web.nix)

## `services.meme-bingo-web.port`

Port to be used for the web server.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
41678
```

**Example:**

```nix
21035
```

**Declared in:** [nixos/modules/services/web-apps/meme-bingo-web.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/meme-bingo-web.nix)
