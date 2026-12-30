---
title: "services.solanum"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.solanum"
license: "MIT"
options: 4
---

# services.solanum

## `services.solanum.enable`

Whether to enable Solanum IRC daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/solanum.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/solanum.nix)

## `services.solanum.config`

Solanum IRC daemon configuration file. check <https://github.com/solanum-ircd/solanum/blob/main/doc/reference.conf> for all options.

**Type:** `string`

**Default:**

```nix
''
  serverinfo {
    name = "irc.example.com";
    sid = "1ix";
    description = "irc!";
  
    vhost = "0.0.0.0";
    vhost6 = "::";
  };
  
  listen {
    host = "0.0.0.0";
    port = 6667;
  };
  
  class "users" {
    number_per_ip = 3;
  };
  
  auth {
    user = "*@*";
    class = "users";
    flags = exceed_limit;
  };
  channel {
    default_split_user_count = 0;
  };
''
```

**Declared in:** [nixos/modules/services/networking/solanum.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/solanum.nix)

## `services.solanum.motd`

Solanum MOTD text.

Solanum will read its MOTD from `/etc/solanum/ircd.motd`. If set, the value of this option will be written to this path.

**Type:** `null or strings concatenated with "\n"`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/solanum.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/solanum.nix)

## `services.solanum.openFilesLimit`

Maximum number of open files. Limits the clients and server connections.

**Type:** `signed integer`

**Default:**

```nix
1024
```

**Declared in:** [nixos/modules/services/networking/solanum.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/solanum.nix)
