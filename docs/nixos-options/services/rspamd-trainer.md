---
title: "services.rspamd-trainer"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.rspamd-trainer"
license: "MIT"
options: 3
---

# services.rspamd-trainer

## `services.rspamd-trainer.enable`

Whether to enable Spam/ham trainer for rspamd.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/mail/rspamd-trainer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/rspamd-trainer.nix)

## `services.rspamd-trainer.secrets`

A list of files containing the various secrets. Should be in the format expected by systemd's `EnvironmentFile` directory. For the IMAP account password use `PASSWORD = mypassword`.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/mail/rspamd-trainer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/rspamd-trainer.nix)

## `services.rspamd-trainer.settings`

IMAP authentication configuration for rspamd-trainer. For supplying the IMAP password, use the `secrets` option.

**Type:** `open submodule of (TOML value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  HOST = "localhost";
  USERNAME = "spam@example.com";
  INBOXPREFIX = "INBOX/";
}
```

**Declared in:** [nixos/modules/services/mail/rspamd-trainer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/rspamd-trainer.nix)
