---
title: "accounts.email"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/accounts.html#opt-accounts.email.certificatesFile"
license: "MIT"
options: 2
---

# accounts.email

**Parts of this page:**

- [accounts.email.accounts](email/accounts.md): 186 options on 5 pages

## `accounts.email.certificatesFile`

Path to default file containing certificate authorities that should be used to validate the connection authenticity. This path may be overridden on a per-account basis.

**Type:** `null or absolute path`

**Default:**

```nix
"/etc/ssl/certs/ca-certificates.crt"
```

**Declared in:** [home-manager/modules/accounts/email.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/email.nix)

## `accounts.email.maildirBasePath`

The base directory for account maildir directories. May be a relative path (e.g. the user setting this value as "MyMaildir"), in which case it is relative the home directory (e.g. resulting in "~/MyMaildir").

**Type:** `string`

**Default:**

```nix
"Maildir"
```

**Declared in:** [home-manager/modules/accounts/email.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/accounts/email.nix)
