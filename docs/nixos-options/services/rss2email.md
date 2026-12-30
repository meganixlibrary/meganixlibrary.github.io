---
title: "services.rss2email"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.rss2email"
license: "MIT"
options: 7
---

# services.rss2email

## `services.rss2email.enable`

Whether to enable rss2email.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/mail/rss2email.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/rss2email.nix)

## `services.rss2email.config`

The configuration to give rss2email.

Default will use system-wide `sendmail` to send the email. This is rss2email's default when running `r2e new`.

This set contains key-value associations that will be set in the `[DEFAULT]` block along with the `to` parameter.

See `man r2e` for more information on which parameters are accepted.

**Type:** `attribute set of (string or signed integer or boolean)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/mail/rss2email.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/rss2email.nix)

## `services.rss2email.feeds`

The feeds to watch.

**Type:** `attribute set of (submodule)`

**Declared in:** [nixos/modules/services/mail/rss2email.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/rss2email.nix)

## `services.rss2email.feeds.<name>.to`

Email address to which to send feed items.

If `null`, this will not be set in the configuration file, and rss2email will make it default to `rss2email.to`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/mail/rss2email.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/rss2email.nix)

## `services.rss2email.feeds.<name>.url`

The URL at which to fetch the feed.

**Type:** `string`

**Declared in:** [nixos/modules/services/mail/rss2email.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/rss2email.nix)

## `services.rss2email.interval`

How often to check the feeds, in systemd interval format

**Type:** `string`

**Default:**

```nix
"12h"
```

**Declared in:** [nixos/modules/services/mail/rss2email.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/rss2email.nix)

## `services.rss2email.to`

Mail address to which to send emails

**Type:** `string`

**Declared in:** [nixos/modules/services/mail/rss2email.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/rss2email.nix)
