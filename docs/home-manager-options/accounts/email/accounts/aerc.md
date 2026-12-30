---
title: "accounts.email.accounts.<name>.aerc"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/accounts.html#opt-accounts.email.accounts._name_.aerc.enable"
license: "MIT"
options: 16
part_of: "accounts/email/accounts.md"
---

# accounts.email.accounts.\<name>.aerc

## `accounts.email.accounts.<name>.aerc.enable`

Whether to enable aerc.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/aerc](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/aerc)

## `accounts.email.accounts.<name>.aerc.extraAccounts`

Extra config added to the configuration section for this account in `accounts.conf`. See [`programs.aerc.extraConfig`](../../../programs/aerc.md#programsaercextraconfig) for the configuration directory and required permission setting, and `aerc-accounts(5)` for the syntax.

**Type:** `attribute set of (values (null, bool, int, string, or float) or a list of values, that will be joined with a comma)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  source = "maildir://~/Maildir/example";
}
```

**Declared in:** [home-manager/modules/programs/aerc](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/aerc)

## `accounts.email.accounts.<name>.aerc.extraBinds`

Extra bindings specific to this account, added to `binds.conf` in aerc's configuration directory (see [`programs.aerc.extraConfig`](../../../programs/aerc.md#programsaercextraconfig)). See `aerc-binds(5)`.

**Type:** `attribute set of (strings concatenated with "\n" or attribute set of (values (null, bool, int, string, or float) or a list of values, that will be joined with a comma))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{ messages = { d = ":move ${folder.trash}<Enter>"; }; }
```

**Declared in:** [home-manager/modules/programs/aerc](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/aerc)

## `accounts.email.accounts.<name>.aerc.extraConfig`

Config specific to this account, added to `aerc.conf`. Aerc only supports per-account UI configuration. For other sections and the configuration directory location, see [`programs.aerc.extraConfig`](../../../programs/aerc.md#programsaercextraconfig). See `aerc-config(5)`.

**Type:** `attribute set of (strings concatenated with "\n" or attribute set of (values (null, bool, int, string, or float) or a list of values, that will be joined with a comma))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  ui = {
    sidebar-width = 25;
  };
}
```

**Declared in:** [home-manager/modules/programs/aerc](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/aerc)

## `accounts.email.accounts.<name>.aerc.imapAuth`

Sets the authentication mechanism if imap is used as the incoming method. See `aerc-imap(5)`.

**Type:** `null or one of "oauthbearer", "xoauth2"`

**Default:**

```nix
null
```

**Example:**

```nix
"auth"
```

**Declared in:** [home-manager/modules/programs/aerc](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/aerc)

## `accounts.email.accounts.<name>.aerc.imapOauth2Params`

Sets the oauth2 params if authentication mechanism oauthbearer or xoauth2 is used. See `aerc-imap(5)`.

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Example:**

```nix
{
  token_endpoint = "<token_endpoint>";
}
```

**Declared in:** [home-manager/modules/programs/aerc](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/aerc)

## `accounts.email.accounts.<name>.aerc.imapOauth2Params.client_id`

The OAuth2 client identifier.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/aerc](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/aerc)

## `accounts.email.accounts.<name>.aerc.imapOauth2Params.client_secret`

The OAuth2 client secret. When the matching `imapAuth` or `smtpAuth` is `oauthbearer` or `xoauth2`, it is URL-encoded into the IMAP `source` or SMTP `outgoing` URL in `accounts.conf`, which is written to the world-readable Nix store, so avoid using a client secret that needs to stay private. Aerc uses the output of [`accounts.email.accounts.<name>.passwordCommand`](../accounts.md#accountsemailaccountsnamepasswordcommand) as the access token, or as the refresh token when `token_endpoint` is set, so the token can stay out of the Nix store.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/aerc](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/aerc)

## `accounts.email.accounts.<name>.aerc.imapOauth2Params.scope`

The OAuth2 requested scope.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/aerc](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/aerc)

## `accounts.email.accounts.<name>.aerc.imapOauth2Params.token_endpoint`

The OAuth2 token endpoint.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/aerc](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/aerc)

## `accounts.email.accounts.<name>.aerc.smtpAuth`

Sets the authentication mechanism if smtp is used as the outgoing method. See `aerc-smtp(5)`.

**Type:** `null or one of "none", "plain", "login", "oauthbearer", "xoauth2"`

**Default:**

```nix
"plain"
```

**Example:**

```nix
"auth"
```

**Declared in:** [home-manager/modules/programs/aerc](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/aerc)

## `accounts.email.accounts.<name>.aerc.smtpOauth2Params`

Sets the oauth2 params if authentication mechanism oauthbearer or xoauth2 is used. See `aerc-imap(5)`.

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Example:**

```nix
{
  token_endpoint = "<token_endpoint>";
}
```

**Declared in:** [home-manager/modules/programs/aerc](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/aerc)

## `accounts.email.accounts.<name>.aerc.smtpOauth2Params.client_id`

The OAuth2 client identifier.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/aerc](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/aerc)

## `accounts.email.accounts.<name>.aerc.smtpOauth2Params.client_secret`

The OAuth2 client secret. When the matching `imapAuth` or `smtpAuth` is `oauthbearer` or `xoauth2`, it is URL-encoded into the IMAP `source` or SMTP `outgoing` URL in `accounts.conf`, which is written to the world-readable Nix store, so avoid using a client secret that needs to stay private. Aerc uses the output of [`accounts.email.accounts.<name>.passwordCommand`](../accounts.md#accountsemailaccountsnamepasswordcommand) as the access token, or as the refresh token when `token_endpoint` is set, so the token can stay out of the Nix store.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/aerc](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/aerc)

## `accounts.email.accounts.<name>.aerc.smtpOauth2Params.scope`

The OAuth2 requested scope.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/aerc](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/aerc)

## `accounts.email.accounts.<name>.aerc.smtpOauth2Params.token_endpoint`

The OAuth2 token endpoint.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/aerc](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/aerc)
