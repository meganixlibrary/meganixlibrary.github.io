---
title: "services.murmur"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.murmur"
license: "MIT"
options: 34
---

# services.murmur

## `services.murmur.enable`

Whether to enable Mumble server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/murmur.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/murmur.nix)

## `services.murmur.package`

The murmur package to use.

**Type:** `package`

**Default:**

```nix
pkgs.murmur
```

**Declared in:** [nixos/modules/services/networking/murmur.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/murmur.nix)

## `services.murmur.allowHtml`

Allow HTML in client messages, comments, and channel descriptions.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/murmur.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/murmur.nix)

## `services.murmur.autobanAttempts`

Number of attempts a client is allowed to make in `autobanTimeframe` seconds, before being banned for `autobanTime`.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
10
```

**Declared in:** [nixos/modules/services/networking/murmur.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/murmur.nix)

## `services.murmur.autobanTime`

The amount of time an IP ban lasts (in seconds).

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
300
```

**Declared in:** [nixos/modules/services/networking/murmur.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/murmur.nix)

## `services.murmur.autobanTimeframe`

Timeframe in which a client can connect without being banned for repeated attempts (in seconds).

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
120
```

**Declared in:** [nixos/modules/services/networking/murmur.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/murmur.nix)

## `services.murmur.bandwidth`

Maximum bandwidth (in bits per second) that clients may send speech at.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
72000
```

**Declared in:** [nixos/modules/services/networking/murmur.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/murmur.nix)

## `services.murmur.bonjour`

Whether to enable Bonjour auto-discovery, which allows clients over your LAN to automatically discover Mumble servers.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/murmur.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/murmur.nix)

## `services.murmur.clientCertRequired`

Whether to enable requiring clients to authenticate via certificates.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/murmur.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/murmur.nix)

## `services.murmur.dbus`

Enable D-Bus remote control. Set to the bus you want Murmur to connect to.

**Type:** `one of <null>, "session", "system"`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/murmur.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/murmur.nix)

## `services.murmur.environmentFile`

Environment file as defined in [`systemd.exec(5)`](https://www.freedesktop.org/software/systemd/man/systemd.exec.html).

Secrets may be passed to the service without adding them to the world-readable Nix store, by specifying placeholder variables as the option value in Nix and setting these variables accordingly in the environment file.

```
  # snippet of murmur-related config
  services.murmur.password = "$MURMURD_PASSWORD";
```

```
  # content of the environment file
  MURMURD_PASSWORD=verysecretpassword
```

Note that this file needs to be available on the host on which `murmur` is running.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"${config.services.murmur.stateDir}/murmurd.env"
```

**Declared in:** [nixos/modules/services/networking/murmur.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/murmur.nix)

## `services.murmur.extraConfig`

Extra configuration to put into murmur.ini.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/murmur.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/murmur.nix)

## `services.murmur.group`

The name of an existing group to use to run the service. If not specified, the default group will be created.

**Type:** `string`

**Default:**

```nix
"murmur"
```

**Declared in:** [nixos/modules/services/networking/murmur.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/murmur.nix)

## `services.murmur.hostName`

Host to bind to. Defaults binding on all addresses.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/murmur.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/murmur.nix)

## `services.murmur.imgMsgLength`

Max length of image messages. Set 0 for no limit.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
131072
```

**Declared in:** [nixos/modules/services/networking/murmur.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/murmur.nix)

## `services.murmur.logDays`

How long to store RPC logs for in the database. Set 0 to keep logs forever, or -1 to disable DB logging.

**Type:** `signed integer`

**Default:**

```nix
31
```

**Declared in:** [nixos/modules/services/networking/murmur.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/murmur.nix)

## `services.murmur.logToFile`

Whether to enable logging to a file instead of journald, which is stored in /var/log/murmur.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/murmur.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/murmur.nix)

## `services.murmur.openFirewall`

Whether to enable opening ports in the firewall for the Mumble server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/murmur.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/murmur.nix)

## `services.murmur.password`

Required password to join server, if specified.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/murmur.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/murmur.nix)

## `services.murmur.port`

Ports to bind to (UDP and TCP).

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
64738
```

**Declared in:** [nixos/modules/services/networking/murmur.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/murmur.nix)

## `services.murmur.registerHostname`

DNS hostname where your server can be reached. This is only needed if you want your server to be accessed by its hostname and not IP - but the name *must* resolve on the internet properly.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/murmur.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/murmur.nix)

## `services.murmur.registerName`

Public server registration name, and also the name of the Root channel. Even if you don't publicly register your server, you probably still want to set this.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/murmur.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/murmur.nix)

## `services.murmur.registerPassword`

Public server registry password, used authenticate your server to the registry to prevent impersonation; required for subsequent registry updates.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/murmur.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/murmur.nix)

## `services.murmur.registerUrl`

URL website for your server.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/murmur.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/murmur.nix)

## `services.murmur.sendVersion`

Send Murmur version in UDP response.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/murmur.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/murmur.nix)

## `services.murmur.stateDir`

Directory to store data for the server.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/murmur"
```

**Declared in:** [nixos/modules/services/networking/murmur.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/murmur.nix)

## `services.murmur.textMsgLength`

Max length of text messages. Set 0 for no limit.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
5000
```

**Declared in:** [nixos/modules/services/networking/murmur.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/murmur.nix)

## `services.murmur.tls.caPath`

Path to your TLS CA certificate.

**Type:** `null or absolute path`

**Default:**

If [`services.murmur.tls.useACMEHost`](#servicesmurmurtlsuseacmehost) is set, defaults to what's provided by the ACME module.

**Declared in:** [nixos/modules/services/networking/murmur.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/murmur.nix)

## `services.murmur.tls.certPath`

Path to your TLS certificate.

**Type:** `null or absolute path`

**Default:**

If [`services.murmur.tls.useACMEHost`](#servicesmurmurtlsuseacmehost) is set, defaults to what's provided by the ACME module.

**Declared in:** [nixos/modules/services/networking/murmur.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/murmur.nix)

## `services.murmur.tls.keyPath`

Path to your TLS key.

**Type:** `null or absolute path`

**Default:**

If [`services.murmur.tls.useACMEHost`](#servicesmurmurtlsuseacmehost) is set, defaults to what's provided by the ACME module.

**Declared in:** [nixos/modules/services/networking/murmur.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/murmur.nix)

## `services.murmur.tls.useACMEHost`

Host of an existing Let's Encrypt certificate to use for TLS. Make sure that the certificate directory is readable by the `murmur` user or group. *Note that this option does not create any certificates and it doesn't add subdomains to existing ones – you will need to create them manually using [`security.acme.certs`](../security/acme.md#securityacmecerts).*

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"mumble.example.com"
```

**Declared in:** [nixos/modules/services/networking/murmur.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/murmur.nix)

## `services.murmur.user`

The name of an existing user to use to run the service. If not specified, the default user will be created.

**Type:** `string`

**Default:**

```nix
"murmur"
```

**Declared in:** [nixos/modules/services/networking/murmur.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/murmur.nix)

## `services.murmur.users`

Maximum number of concurrent clients allowed.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
100
```

**Declared in:** [nixos/modules/services/networking/murmur.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/murmur.nix)

## `services.murmur.welcometext`

Welcome message for connected clients.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/murmur.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/murmur.nix)
