---
title: "services.taskserver"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.taskserver"
license: "MIT"
options: 31
---

# services.taskserver

## `services.taskserver.enable`

Whether to enable the Taskwarrior 2 server.

More instructions about NixOS in conjunction with Taskserver can be found [in the NixOS manual](https://nixos.org/manual/nixos/stable/index.html#module-services-taskserver).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/taskserver](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/taskserver)

## `services.taskserver.allowedClientIDs`

A list of regular expressions that are matched against the reported client id (such as `task 2.3.0`).

The values `all` or `none` have special meaning. Overridden by any entry in the option [`services.taskserver.disallowedClientIDs`](#servicestaskserverdisallowedclientids).

**Type:** `string or list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "[Tt]ask [2-9]+"
]
```

**Declared in:** [nixos/modules/services/misc/taskserver](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/taskserver)

## `services.taskserver.ciphers`

List of GnuTLS ciphers to use. See the GnuTLS documentation about priority strings at <https://gnutls.org/manual/html_node/Priority-Strings.html> for full details.

**Type:** `null or strings concatenated with ":"`

**Default:**

```nix
null
```

**Example:**

```nix
"NORMAL:-VERS-SSL3.0"
```

**Declared in:** [nixos/modules/services/misc/taskserver](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/taskserver)

## `services.taskserver.config`

Configuration options to pass to Taskserver.

The options here are the same as described in `taskdrc(5)` from the `taskwarrior2` package, but with one difference:

The `server` option is `server.listen` here, because the `server` option would collide with other options like `server.cert` and we would run in a type error (attribute set versus string).

Nix types like integers or booleans are automatically converted to the right values Taskserver would expect.

**Type:** `attribute set`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  client = {
    cert = "/tmp/debugging.cert";
  };
}
```

**Declared in:** [nixos/modules/services/misc/taskserver](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/taskserver)

## `services.taskserver.confirmation`

Determines whether certain commands are confirmed.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/taskserver](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/taskserver)

## `services.taskserver.dataDir`

Data directory for Taskserver.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/taskserver"
```

**Declared in:** [nixos/modules/services/misc/taskserver](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/taskserver)

## `services.taskserver.debug`

Logs debugging information.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/taskserver](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/taskserver)

## `services.taskserver.disallowedClientIDs`

A list of regular expressions that are matched against the reported client id (such as `task 2.3.0`).

The values `all` or `none` have special meaning. Any entry here overrides those in [`services.taskserver.allowedClientIDs`](#servicestaskserverallowedclientids).

**Type:** `string or list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "[Tt]ask [2-9]+"
]
```

**Declared in:** [nixos/modules/services/misc/taskserver](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/taskserver)

## `services.taskserver.extensions`

Fully qualified path of the Taskserver extension scripts. Currently there are none.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/taskserver](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/taskserver)

## `services.taskserver.fqdn`

The fully qualified domain name of this server, which is also used as the common name in the certificates.

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/misc/taskserver](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/taskserver)

## `services.taskserver.group`

Group for Taskserver.

**Type:** `string`

**Default:**

```nix
"taskd"
```

**Declared in:** [nixos/modules/services/misc/taskserver](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/taskserver)

## `services.taskserver.ipLog`

Logs the IP addresses of incoming requests.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/taskserver](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/taskserver)

## `services.taskserver.listenHost`

The address (IPv4, IPv6 or DNS) to listen on.

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Example:**

```nix
"::"
```

**Declared in:** [nixos/modules/services/misc/taskserver](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/taskserver)

## `services.taskserver.listenPort`

Port number of the Taskserver.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
53589
```

**Declared in:** [nixos/modules/services/misc/taskserver](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/taskserver)

## `services.taskserver.openFirewall`

Whether to open the firewall for the specified Taskserver port.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/taskserver](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/taskserver)

## `services.taskserver.organisations`

An attribute set where the keys name the organisation and the values are a set of lists of `users` and `groups`.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  myShinyOrganisation = {
    groups = [
      "staff"
      "outsiders"
    ];
    users = [
      "alice"
      "bob"
    ];
  };
  yetAnotherOrganisation = {
    users = [
      "foo"
      "bar"
    ];
  };
}
```

**Declared in:** [nixos/modules/services/misc/taskserver](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/taskserver)

## `services.taskserver.organisations.<name>.groups`

A list of group names that belong to the organization.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "workers"
  "slackers"
]
```

**Declared in:** [nixos/modules/services/misc/taskserver](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/taskserver)

## `services.taskserver.organisations.<name>.users`

A list of user names that belong to the organization.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "alice"
  "bob"
]
```

**Declared in:** [nixos/modules/services/misc/taskserver](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/taskserver)

## `services.taskserver.pki.auto.bits`

The bit size for generated keys.

> **Note:** This option is for the automatically handled CA and will be ignored if any of the `services.taskserver.pki.manual.*` options are set.

**Type:** `signed integer`

**Default:**

```nix
4096
```

**Example:**

```nix
2048
```

**Declared in:** [nixos/modules/services/misc/taskserver](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/taskserver)

## `services.taskserver.pki.auto.expiration.ca`

The expiration time of the CA certificate in days or `null` for no expiration time.

> **Note:** This option is for the automatically handled CA and will be ignored if any of the `services.taskserver.pki.manual.*` options are set.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Example:**

```nix
365
```

**Declared in:** [nixos/modules/services/misc/taskserver](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/taskserver)

## `services.taskserver.pki.auto.expiration.client`

The expiration time of client certificates in days or `null` for no expiration time.

> **Note:** This option is for the automatically handled CA and will be ignored if any of the `services.taskserver.pki.manual.*` options are set.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Example:**

```nix
365
```

**Declared in:** [nixos/modules/services/misc/taskserver](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/taskserver)

## `services.taskserver.pki.auto.expiration.crl`

The expiration time of the certificate revocation list (CRL) in days or `null` for no expiration time.

> **Note:** This option is for the automatically handled CA and will be ignored if any of the `services.taskserver.pki.manual.*` options are set.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Example:**

```nix
365
```

**Declared in:** [nixos/modules/services/misc/taskserver](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/taskserver)

## `services.taskserver.pki.auto.expiration.server`

The expiration time of the server certificate in days or `null` for no expiration time.

> **Note:** This option is for the automatically handled CA and will be ignored if any of the `services.taskserver.pki.manual.*` options are set.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Example:**

```nix
365
```

**Declared in:** [nixos/modules/services/misc/taskserver](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/taskserver)

## `services.taskserver.pki.manual.ca.cert`

Fully qualified path to the CA certificate.

> **Note:** Setting this option will prevent automatic CA creation and handling.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/taskserver](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/taskserver)

## `services.taskserver.pki.manual.server.cert`

Fully qualified path to the server certificate.

> **Note:** Setting this option will prevent automatic CA creation and handling.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/taskserver](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/taskserver)

## `services.taskserver.pki.manual.server.crl`

Fully qualified path to the server certificate revocation list.

> **Note:** Setting this option will prevent automatic CA creation and handling.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/taskserver](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/taskserver)

## `services.taskserver.pki.manual.server.key`

Fully qualified path to the server key.

> **Note:** Setting this option will prevent automatic CA creation and handling.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/taskserver](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/taskserver)

## `services.taskserver.queueSize`

Size of the connection backlog, see `listen(2)`.

**Type:** `signed integer`

**Default:**

```nix
10
```

**Declared in:** [nixos/modules/services/misc/taskserver](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/taskserver)

## `services.taskserver.requestLimit`

Size limit of incoming requests, in bytes.

**Type:** `signed integer`

**Default:**

```nix
1048576
```

**Declared in:** [nixos/modules/services/misc/taskserver](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/taskserver)

## `services.taskserver.trust`

Determines how client certificates are validated.

The value `allow all` performs no client certificate validation. This is not recommended. The value `strict` causes the client certificate to be validated against a CA.

**Type:** `one of "allow all", "strict"`

**Default:**

```nix
"strict"
```

**Declared in:** [nixos/modules/services/misc/taskserver](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/taskserver)

## `services.taskserver.user`

User for Taskserver.

**Type:** `string`

**Default:**

```nix
"taskd"
```

**Declared in:** [nixos/modules/services/misc/taskserver](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/taskserver)
