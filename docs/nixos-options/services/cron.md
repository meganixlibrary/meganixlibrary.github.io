---
title: "services.cron"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.cron"
license: "MIT"
options: 4
---

# services.cron

## `services.cron.enable`

Whether to enable the Vixie cron daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/scheduling/cron.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/scheduling/cron.nix)

## `services.cron.cronFiles`

A list of extra crontab files that will be read and appended to the main crontab file when the cron service starts.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/scheduling/cron.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/scheduling/cron.nix)

## `services.cron.mailto`

Email address to which job output will be mailed.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/scheduling/cron.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/scheduling/cron.nix)

## `services.cron.systemCronJobs`

A list of Cron jobs to be appended to the system-wide crontab. See the manual page for crontab for the expected format. If you want to get the results mailed you must setuid sendmail. See [`security.wrappers`](../security/wrappers.md#securitywrappers-1)

If neither /var/cron/cron.deny nor /var/cron/cron.allow exist only root is allowed to have its own crontab file. The /var/cron/cron.deny file is created automatically for you, so every user can use a crontab.

Many nixos modules set systemCronJobs, so if you decide to disable vixie cron and enable another cron daemon, you may want it to get its system crontab based on systemCronJobs.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ "* * * * *  test   ls -l / > /tmp/cronout 2>&1"
  "* * * * *  eelco  echo Hello World > /home/eelco/cronout"
]
```

**Declared in:** [nixos/modules/services/scheduling/cron.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/scheduling/cron.nix)
