---
title: "services.getmail"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/getmail.html"
license: "MIT"
options: 3
---

# services.getmail

## `services.getmail.enable`

Whether to enable the getmail systemd service to automatically retrieve mail.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/getmail.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/getmail.nix)

## `services.getmail.package`

The getmail package to use.

**Type:** `package`

**Default:**

```nix
pkgs.getmail6
```

**Declared in:** [home-manager/modules/services/getmail.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/getmail.nix)

## `services.getmail.frequency`

The refresh frequency. Check `man systemd.time` for more information on the syntax. If you use a gpg-agent in combination with the passwordCommand, keep the poll frequency below the cache-ttl value (as set by the `default`) to avoid pinentry asking permanently for a password.

**Type:** `string`

**Default:**

```nix
"*:0/5"
```

**Example:**

```nix
"hourly"
```

**Declared in:** [home-manager/modules/services/getmail.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/getmail.nix)
