---
title: "services.asterisk"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.asterisk"
license: "MIT"
options: 6
---

# services.asterisk

## `services.asterisk.enable`

Whether to enable the Asterisk PBX server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/asterisk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/asterisk.nix)

## `services.asterisk.package`

The asterisk package to use.

**Type:** `package`

**Default:**

```nix
pkgs.asterisk
```

**Declared in:** [nixos/modules/services/networking/asterisk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/asterisk.nix)

## `services.asterisk.confFiles`

Sets the content of config files (typically ending with `.conf`) in the Asterisk configuration directory.

Note that if you want to change `asterisk.conf`, it is preferable to use the [`services.asterisk.extraConfig`](#servicesasteriskextraconfig) option over this option. If `"asterisk.conf"` is specified with the `confFiles` option (not recommended), you must be prepared to set your own `astetcdir` path.

See <https://www.asterisk.org/community/documentation/> for more examples of what is possible here.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "extensions.conf" = ''
    [tests]
    ; Dial 100 for "hello, world"
    exten => 100,1,Answer()
    same  =>     n,Wait(1)
    same  =>     n,Playback(hello-world)
    same  =>     n,Hangup()

    [softphones]
    include => tests

    [unauthorized]
  '';
  "sip.conf" = ''
    [general]
    allowguest=no              ; Require authentication
    context=unauthorized       ; Send unauthorized users to /dev/null
    srvlookup=no               ; Don't do DNS lookup
    udpbindaddr=0.0.0.0        ; Listen on all interfaces
    nat=force_rport,comedia    ; Assume device is behind NAT

    [softphone](!)
    type=friend                ; Match on username first, IP second
    context=softphones         ; Send to softphones context in
                               ; extensions.conf file
    host=dynamic               ; Device will register with asterisk
    disallow=all               ; Manually specify codecs to allow
    allow=g722
    allow=ulaw
    allow=alaw

    [myphone](softphone)
    secret=GhoshevFew          ; Change this password!
  '';
  "logger.conf" = ''
    [general]

    [logfiles]
    ; Add debug output to log
    syslog.local0 => notice,warning,error,debug
  '';
}
```

**Declared in:** [nixos/modules/services/networking/asterisk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/asterisk.nix)

## `services.asterisk.extraArguments`

Additional command line arguments to pass to Asterisk.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "-vvvddd"
  "-e"
  "1024"
]
```

**Declared in:** [nixos/modules/services/networking/asterisk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/asterisk.nix)

## `services.asterisk.extraConfig`

Extra configuration options appended to the default `asterisk.conf` file.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  [options]
  verbose=3
  debug=3
''
```

**Declared in:** [nixos/modules/services/networking/asterisk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/asterisk.nix)

## `services.asterisk.useTheseDefaultConfFiles`

Sets these config files to the default content. The default value for this option contains all necesscary files to avoid errors at startup. This does not override settings via [`services.asterisk.confFiles`](#servicesasteriskconffiles).

**Type:** `list of string`

**Default:**

```nix
[
  "ari.conf"
  "acl.conf"
  "agents.conf"
  "amd.conf"
  "calendar.conf"
  "cdr.conf"
  "cdr_syslog.conf"
  "cdr_custom.conf"
  "cel.conf"
  "cel_custom.conf"
  "cli_aliases.conf"
  "confbridge.conf"
  "dundi.conf"
  "features.conf"
  "hep.conf"
  "iax.conf"
  "pjsip.conf"
  "pjsip_wizard.conf"
  "phone.conf"
  "phoneprov.conf"
  "queues.conf"
  "res_config_sqlite3.conf"
  "res_parking.conf"
  "statsd.conf"
  "udptl.conf"
  "unistim.conf"
]
```

**Example:**

```nix
[
  "sip.conf"
  "dundi.conf"
]
```

**Declared in:** [nixos/modules/services/networking/asterisk.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/asterisk.nix)
