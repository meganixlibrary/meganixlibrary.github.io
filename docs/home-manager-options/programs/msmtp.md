---
title: "programs.msmtp"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/msmtp.html"
license: "MIT"
options: 3
---

# programs.msmtp

## `programs.msmtp.enable`

Whether to enable msmtp.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/msmtp](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/msmtp)

## `programs.msmtp.package`

The msmtp package to use.

**Type:** `package`

**Default:**

```nix
pkgs.msmtp
```

**Declared in:** [home-manager/modules/programs/msmtp](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/msmtp)

## `programs.msmtp.configContent`

Content added to msmtp config. See <https://marlam.de/msmtp/msmtprc.txt> for examples.

Note, if running msmtp fails with the error message "account default was already defined" then you probably have an account command here. Account commands should be placed in [`accounts.email.accounts.<name>.msmtp.extraConfig`](../accounts/email/accounts.md#accountsemailaccountsnamemsmtpextraconfig).

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
lib.mkOrder 1200 '''
  set syslog
''';
```

**Declared in:** [home-manager/modules/programs/msmtp](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/msmtp)
