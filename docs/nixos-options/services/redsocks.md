---
title: "services.redsocks"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.redsocks"
license: "MIT"
options: 16
---

# services.redsocks

## `services.redsocks.enable`

Whether to enable redsocks.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/redsocks.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/redsocks.nix)

## `services.redsocks.chroot`

Chroot under which to run redsocks. Log file is opened before chroot, but if logging to syslog /etc/localtime may be required.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/redsocks.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/redsocks.nix)

## `services.redsocks.log`

Where to send logs.

Possible values are:

- stderr
- file:/path/to/file
- syslog:FACILITY where FACILITY is any of "daemon", "local0", etc.

**Type:** `string`

**Default:**

```nix
"stderr"
```

**Declared in:** [nixos/modules/services/networking/redsocks.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/redsocks.nix)

## `services.redsocks.log_debug`

Log connection progress.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/redsocks.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/redsocks.nix)

## `services.redsocks.log_info`

Log start and end of client sessions.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/redsocks.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/redsocks.nix)

## `services.redsocks.redsocks`

Local port to proxy associations to be performed.

The example shows how to configure a proxy to handle port 80 as HTTP relay, and all other ports as HTTP connect.

**Type:** `list of (submodule)`

**Example:**

```nix
[
  {
    doNotRedirect = [
      "-d 1.2.0.0/16"
    ];
    port = 23456;
    proxy = "1.2.3.4:8080";
    redirectCondition = "--dport 80";
    type = "http-relay";
  }
  {
    doNotRedirect = [
      "-d 1.2.0.0/16"
    ];
    port = 23457;
    proxy = "1.2.3.4:8080";
    redirectCondition = true;
    type = "http-connect";
  }
]
```

**Declared in:** [nixos/modules/services/networking/redsocks.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/redsocks.nix)

## `services.redsocks.redsocks.*.disclose_src`

Way to disclose client IP to the proxy.

- "false": do not disclose

http-connect supports the following ways:

- "X-Forwarded-For": add header "X-Forwarded-For: IP"
- "Forwarded_ip": add header "Forwarded: for=IP" (see RFC7239)
- "Forwarded_ipport": add header 'Forwarded: for="IP:port"'

**Type:** `one of "false", "X-Forwarded-For", "Forwarded_ip", "Forwarded_ipport"`

**Default:**

```nix
"false"
```

**Declared in:** [nixos/modules/services/networking/redsocks.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/redsocks.nix)

## `services.redsocks.redsocks.*.doNotRedirect`

Iptables filters that if matched will get the packet off of redsocks.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "-d 1.2.3.4"
]
```

**Declared in:** [nixos/modules/services/networking/redsocks.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/redsocks.nix)

## `services.redsocks.redsocks.*.ip`

IP on which redsocks should listen. Defaults to 127.0.0.1 for security reasons.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/networking/redsocks.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/redsocks.nix)

## `services.redsocks.redsocks.*.login`

Login to send to proxy.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/redsocks.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/redsocks.nix)

## `services.redsocks.redsocks.*.password`

Password to send to proxy. WARNING, this will end up world-readable in the store! Awaiting https://github.com/NixOS/nix/issues/8 to be able to fix.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/redsocks.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/redsocks.nix)

## `services.redsocks.redsocks.*.port`

Port on which redsocks should listen.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
12345
```

**Declared in:** [nixos/modules/services/networking/redsocks.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/redsocks.nix)

## `services.redsocks.redsocks.*.proxy`

Proxy through which redsocks should forward incoming traffic. Example: "example.org:8080"

**Type:** `string`

**Declared in:** [nixos/modules/services/networking/redsocks.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/redsocks.nix)

## `services.redsocks.redsocks.*.redirectCondition`

Conditions to make outbound packets go through this redsocks instance.

If set to false, no packet will be forwarded. If set to true, all packets will be forwarded (except packets excluded by redirectInternetOnly).

If set to a string, this is an iptables filter that will be matched against packets before getting them into redsocks. For example, setting it to "--dport 80" will only send packets to port 80 to redsocks. Note "-p tcp" is always implicitly added, as udp can only be proxied through redudp or the like.

**Type:** `boolean or string`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/redsocks.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/redsocks.nix)

## `services.redsocks.redsocks.*.redirectInternetOnly`

Exclude all non-globally-routable IPs from redsocks

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/redsocks.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/redsocks.nix)

## `services.redsocks.redsocks.*.type`

Type of proxy.

**Type:** `one of "socks4", "socks5", "http-connect", "http-relay"`

**Declared in:** [nixos/modules/services/networking/redsocks.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/redsocks.nix)
