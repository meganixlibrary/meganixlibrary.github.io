---
title: "services.open-web-calendar"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.open-web-calendar"
license: "MIT"
options: 6
---

# services.open-web-calendar

## `services.open-web-calendar.enable`

Whether to enable OpenWebCalendar service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/open-web-calendar.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/open-web-calendar.nix)

## `services.open-web-calendar.package`

The open-web-calendar package to use.

**Type:** `package`

**Default:**

```nix
pkgs.open-web-calendar
```

**Declared in:** [nixos/modules/services/web-apps/open-web-calendar.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/open-web-calendar.nix)

## `services.open-web-calendar.calendarSettings`

Configure the default calendar.

See the documentation options in <https://open-web-calendar.quelltext.eu/host/configure/#configuring-the-default-calendar> and <https://github.com/niccokunzmann/open-web-calendar/blob/master/open_web_calendar/default_specification.yml>.

Individual calendar instances can be further configured outside this module, by specifying the `specification_url` parameter.

**Type:** `open submodule of (JSON value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/open-web-calendar.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/open-web-calendar.nix)

## `services.open-web-calendar.domain`

The domain under which open-web-calendar is made available

**Type:** `string`

**Example:**

```nix
"open-web-calendar.example.org"
```

**Declared in:** [nixos/modules/services/web-apps/open-web-calendar.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/open-web-calendar.nix)

## `services.open-web-calendar.settings`

Configuration for the server. These are set as environment variables to the gunicorn/flask service.

See the documentation options in <https://open-web-calendar.quelltext.eu/host/configure/#configuring-the-server>.

**Type:** `open submodule of attribute set of (atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/open-web-calendar.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/open-web-calendar.nix)

## `services.open-web-calendar.settings.ALLOWED_HOSTS`

The hosts that the Open Web Calendar permits. This is required to mitigate the Host Header Injection vulnerability.

We always set this to the empty list, as Nginx already checks the Host header.

**Type:** `string` (read only)

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/web-apps/open-web-calendar.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/open-web-calendar.nix)
