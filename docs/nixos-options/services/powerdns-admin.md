---
title: "services.powerdns-admin"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.powerdns-admin"
license: "MIT"
options: 5
---

# services.powerdns-admin

## `services.powerdns-admin.enable`

Whether to enable the PowerDNS web interface.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/powerdns-admin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/powerdns-admin.nix)

## `services.powerdns-admin.config`

Configuration python file. See [the example configuration](https://github.com/ngoduykhanh/PowerDNS-Admin/blob/v2026.08.1/configs/development.py) for options. Also see [Flask Session configuration](https://flask-session.readthedocs.io/en/latest/config.html#SESSION_TYPE) as the version shipped with NixOS is more recent than the one PowerDNS-Admin expects and it requires explicit configuration.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
''
  import cachelib
  
  BIND_ADDRESS = '127.0.0.1'
  PORT = 8000
  SQLALCHEMY_DATABASE_URI = 'postgresql://powerdnsadmin@/powerdnsadmin?host=/run/postgresql'
  SESSION_TYPE = 'cachelib'
  SESSION_CACHELIB = cachelib.simple.SimpleCache()
''
```

**Declared in:** [nixos/modules/services/web-apps/powerdns-admin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/powerdns-admin.nix)

## `services.powerdns-admin.extraArgs`

Extra arguments passed to powerdns-admin.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ "-b" "127.0.0.1:8000" ]
```

**Declared in:** [nixos/modules/services/web-apps/powerdns-admin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/powerdns-admin.nix)

## `services.powerdns-admin.saltFile`

The salt used for serialization. This should be set, otherwise the default is used. Set this to null to ignore this setting and configure it through another way.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/etc/powerdns-admin/salt"
```

**Declared in:** [nixos/modules/services/web-apps/powerdns-admin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/powerdns-admin.nix)

## `services.powerdns-admin.secretKeyFile`

The secret used to create cookies. This needs to be set, otherwise the default is used and everyone can forge valid login cookies. Set this to null to ignore this setting and configure it through another way.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/etc/powerdns-admin/secret"
```

**Declared in:** [nixos/modules/services/web-apps/powerdns-admin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/powerdns-admin.nix)
