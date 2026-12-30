---
title: "services.cyrus-imap"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.cyrus-imap"
license: "MIT"
options: 18
---

# services.cyrus-imap

## `services.cyrus-imap.enable`

Whether to enable Cyrus IMAP, an email, contacts and calendar server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/mail/cyrus-imap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/cyrus-imap.nix)

## `services.cyrus-imap.cyrusConfigFile`

Path to the configuration file used for Cyrus.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/mail/cyrus-imap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/cyrus-imap.nix)

## `services.cyrus-imap.cyrusSettings`

Cyrus configuration settings. See [cyrus.conf(5)](https://www.cyrusimap.org/imap/reference/manpages/configs/cyrus.conf.html)

**Type:** `open submodule of attribute set of attribute set of (boolean or signed integer or list of string)`

**Declared in:** [nixos/modules/services/mail/cyrus-imap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/cyrus-imap.nix)

## `services.cyrus-imap.cyrusSettings.DAEMON`

This section lists long running daemons to start before any SERVICES are spawned. `master(8)` will ensure that these processes are running, restarting any process which dies or forks. All listed processes will be shutdown when `master(8)` is exiting.

**Type:** `unspecified value`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/mail/cyrus-imap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/cyrus-imap.nix)

## `services.cyrus-imap.cyrusSettings.EVENTS`

This section lists processes that should be run at specific intervals, similar to cron jobs. This section is typically used to perform scheduled cleanup/maintenance.

**Type:** `unspecified value`

**Default:**

```nix
{
  checkpoint = {
    cmd = [
      "ctl_cyrusdb"
      "-c"
    ];
    period = 30;
  };
  deleteprune = {
    at = 430;
    cmd = [
      "cyr_expire"
      "-E"
      "4"
      "-D"
      "28"
    ];
  };
  delprune = {
    at = 400;
    cmd = [
      "cyr_expire"
      "-E"
      "3"
    ];
  };
  expungeprune = {
    at = 445;
    cmd = [
      "cyr_expire"
      "-E"
      "4"
      "-X"
      "28"
    ];
  };
  tlsprune = {
    at = 400;
    cmd = [
      "tls_prune"
    ];
  };
}
```

**Declared in:** [nixos/modules/services/mail/cyrus-imap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/cyrus-imap.nix)

## `services.cyrus-imap.cyrusSettings.SERVICES`

This section is the heart of the cyrus.conf file. It lists the processes that should be spawned to handle client connections made on certain Internet/UNIX sockets.

**Type:** `unspecified value`

**Default:**

```nix
{
  imap = {
    cmd = [
      "imapd"
    ];
    listen = "imap";
    prefork = 0;
  };
  lmtpunix = {
    cmd = [
      "lmtpd"
    ];
    listen = "/run/cyrus/lmtp";
    prefork = 0;
  };
  notify = {
    cmd = [
      "notifyd"
    ];
    listen = "/run/cyrus/notify";
    prefork = 0;
    proto = "udp";
  };
  pop3 = {
    cmd = [
      "pop3d"
    ];
    listen = "pop3";
    prefork = 0;
  };
}
```

**Declared in:** [nixos/modules/services/mail/cyrus-imap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/cyrus-imap.nix)

## `services.cyrus-imap.cyrusSettings.START`

This section lists the processes to run before any SERVICES are spawned. This section is typically used to initialize databases. Master itself will not startup until all tasks in START have completed, so put no blocking commands here.

**Type:** `unspecified value`

**Default:**

```nix
{
  recover = {
    cmd = [
      "ctl_cyrusdb"
      "-r"
    ];
  };
}
```

**Declared in:** [nixos/modules/services/mail/cyrus-imap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/cyrus-imap.nix)

## `services.cyrus-imap.debug`

Whether to enable debugging messages for the Cyrus master process.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/mail/cyrus-imap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/cyrus-imap.nix)

## `services.cyrus-imap.group`

Cyrus IMAP group name. If this is not set, a group named `cyrus` will be created.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/mail/cyrus-imap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/cyrus-imap.nix)

## `services.cyrus-imap.imapdConfigFile`

Path to the configuration file used for cyrus-imap.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/mail/cyrus-imap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/cyrus-imap.nix)

## `services.cyrus-imap.imapdSettings`

IMAP configuration settings. See [imapd.conf(5)](https://www.cyrusimap.org/imap/reference/manpages/configs/imapd.conf.html)

**Type:** `open submodule of attribute set of (string or signed integer or boolean or list of string)`

**Default:**

```nix
{
  admins = [
    "cyrus"
  ];
  allowplaintext = true;
  defaultdomain = "localhost";
  defaultpartition = "default";
  duplicate_db_path = "/run/cyrus/db/deliver.db";
  hashimapspool = true;
  httpmodules = [
    "carddav"
    "caldav"
  ];
  mboxname_lockpath = "/run/cyrus/lock";
  partition-default = "/var/lib/cyrus/storage";
  popminpoll = 1;
  proc_path = "/run/cyrus/proc";
  ptscache_db_path = "/run/cyrus/db/ptscache.db";
  sasl_auto_transition = true;
  sasl_pwcheck_method = [
    "saslauthd"
  ];
  sievedir = "/var/lib/cyrus/sieve";
  statuscache_db_path = "/run/cyrus/db/statuscache.db";
  syslog_prefix = "cyrus";
  tls_client_ca_dir = "/etc/ssl/certs";
  tls_session_timeout = 1440;
  tls_sessions_db_path = "/run/cyrus/db/tls_sessions.db";
  virtdomains = "on";
}
```

**Declared in:** [nixos/modules/services/mail/cyrus-imap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/cyrus-imap.nix)

## `services.cyrus-imap.imapdSettings.configdirectory`

The pathname of the IMAP configuration directory.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/cyrus"
```

**Declared in:** [nixos/modules/services/mail/cyrus-imap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/cyrus-imap.nix)

## `services.cyrus-imap.imapdSettings.idlesocket`

Unix socket that idled listens on.

**Type:** `absolute path`

**Default:**

```nix
"/run/cyrus/idle"
```

**Declared in:** [nixos/modules/services/mail/cyrus-imap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/cyrus-imap.nix)

## `services.cyrus-imap.imapdSettings.lmtpsocket`

Unix socket that lmtpd listens on, used by `deliver(8)`. This should match the path specified in `cyrus.conf(5)`.

**Type:** `absolute path`

**Default:**

```nix
"/run/cyrus/lmtp"
```

**Declared in:** [nixos/modules/services/mail/cyrus-imap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/cyrus-imap.nix)

## `services.cyrus-imap.imapdSettings.notifysocket`

Unix domain socket that the mail notification daemon listens on.

**Type:** `absolute path`

**Default:**

```nix
"/run/cyrus/notify"
```

**Declared in:** [nixos/modules/services/mail/cyrus-imap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/cyrus-imap.nix)

## `services.cyrus-imap.listenQueue`

Socket listen queue backlog size. See `listen(2)` for more information about a backlog. Default is 32, which may be increased if you have a very high connection rate.

**Type:** `signed integer`

**Default:**

```nix
32
```

**Declared in:** [nixos/modules/services/mail/cyrus-imap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/cyrus-imap.nix)

## `services.cyrus-imap.tmpDBDir`

Location where DB files are stored. Databases in this directory are recreated upon startup, so ideally they should live in ephemeral storage for best performance.

**Type:** `absolute path`

**Default:**

```nix
"/run/cyrus/db"
```

**Declared in:** [nixos/modules/services/mail/cyrus-imap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/cyrus-imap.nix)

## `services.cyrus-imap.user`

Cyrus IMAP user name. If this is not set, a user named `cyrus` will be created.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/mail/cyrus-imap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/cyrus-imap.nix)
