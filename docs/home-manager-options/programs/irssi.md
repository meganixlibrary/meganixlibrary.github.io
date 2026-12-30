---
title: "programs.irssi"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/irssi.html"
license: "MIT"
options: 17
---

# programs.irssi

## `programs.irssi.enable`

Whether to enable the Irssi chat client.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/irssi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/irssi.nix)

## `programs.irssi.package`

The irssi package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.irssi
```

**Declared in:** [home-manager/modules/programs/irssi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/irssi.nix)

## `programs.irssi.aliases`

An attribute set that maps aliases to commands.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  BYE = "quit";
  J = "join";
}
```

**Declared in:** [home-manager/modules/programs/irssi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/irssi.nix)

## `programs.irssi.extraConfig`

These lines are appended to the Irssi configuration.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [home-manager/modules/programs/irssi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/irssi.nix)

## `programs.irssi.networks`

An attribute set of chat networks.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  liberachat = {
    channels = {
      nixos = {
        autoJoin = true;
      };
    };
    nick = "hmuser";
    server = {
      address = "irc.libera.chat";
      autoConnect = true;
      port = 6697;
    };
  };
}
```

**Declared in:** [home-manager/modules/programs/irssi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/irssi.nix)

## `programs.irssi.networks.<name>.autoCommands`

List of commands to execute on connect.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [home-manager/modules/programs/irssi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/irssi.nix)

## `programs.irssi.networks.<name>.channels`

Channels for the given network.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/irssi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/irssi.nix)

## `programs.irssi.networks.<name>.channels.<name>.autoJoin`

Whether to join this channel on connect.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/irssi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/irssi.nix)

## `programs.irssi.networks.<name>.nick`

Nickname in that network.

**Type:** `string`

**Declared in:** [home-manager/modules/programs/irssi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/irssi.nix)

## `programs.irssi.networks.<name>.saslExternal`

Enable SASL external authentication. This requires setting a path in [`programs.irssi.networks.<name>.server.ssl.certificateFile`](#programsirssinetworksnameserversslcertificatefile).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/irssi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/irssi.nix)

## `programs.irssi.networks.<name>.server.address`

Address of the chat server.

**Type:** `string`

**Declared in:** [home-manager/modules/programs/irssi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/irssi.nix)

## `programs.irssi.networks.<name>.server.autoConnect`

Whether Irssi connects to the server on launch.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/irssi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/irssi.nix)

## `programs.irssi.networks.<name>.server.port`

Port of the chat server.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
6667
```

**Declared in:** [home-manager/modules/programs/irssi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/irssi.nix)

## `programs.irssi.networks.<name>.server.ssl.enable`

Whether SSL should be used.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/irssi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/irssi.nix)

## `programs.irssi.networks.<name>.server.ssl.certificateFile`

Path to a file containing the certificate used for client authentication to the server.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/irssi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/irssi.nix)

## `programs.irssi.networks.<name>.server.ssl.verify`

Whether the SSL certificate should be verified.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/irssi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/irssi.nix)

## `programs.irssi.networks.<name>.type`

Type of the network.

**Type:** `string`

**Default:**

```nix
"IRC"
```

**Declared in:** [home-manager/modules/programs/irssi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/irssi.nix)
