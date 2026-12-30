---
title: "services.redis"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.redis"
license: "MIT"
options: 37
---

# services.redis

## `services.redis.package`

The redis package to use.

**Type:** `package`

**Default:**

```nix
pkgs.redis
```

**Declared in:** [nixos/modules/services/databases/redis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/redis.nix)

## `services.redis.servers`

Configuration of multiple `redis-server` instances.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/databases/redis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/redis.nix)

## `services.redis.servers.<name>.enable`

Whether to enable Redis server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/databases/redis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/redis.nix)

## `services.redis.servers.<name>.appendFsync`

How often to fsync the append-only log, options: no, always, everysec.

**Type:** `string`

**Default:**

```nix
"everysec"
```

**Declared in:** [nixos/modules/services/databases/redis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/redis.nix)

## `services.redis.servers.<name>.appendOnly`

By default data is only periodically persisted to disk, enable this option to use an append-only file for improved persistence.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/databases/redis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/redis.nix)

## `services.redis.servers.<name>.bind`

The IP interface to bind to. `null` means "all interfaces".

**Type:** `null or string`

**Default:**

```nix
"127.0.0.1"
```

**Example:**

```nix
"192.0.2.1"
```

**Declared in:** [nixos/modules/services/databases/redis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/redis.nix)

## `services.redis.servers.<name>.databases`

Set the number of databases.

**Type:** `signed integer`

**Default:**

```nix
16
```

**Declared in:** [nixos/modules/services/databases/redis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/redis.nix)

## `services.redis.servers.<name>.extraParams`

Extra parameters to append to redis-server invocation

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--sentinel"
]
```

**Declared in:** [nixos/modules/services/databases/redis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/redis.nix)

## `services.redis.servers.<name>.group`

Group account under which this instance of redis-server runs.

> **Note:** If left as the default value this group will automatically be created on system activation, otherwise you are responsible for ensuring the group exists before the redis service starts.

**Type:** `string`

**Default:**

```nix
config.user
```

**Declared in:** [nixos/modules/services/databases/redis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/redis.nix)

## `services.redis.servers.<name>.logLevel`

Specify the server verbosity level, options: debug, verbose, notice, warning.

**Type:** `string`

**Default:**

```nix
"notice"
```

**Example:**

```nix
"debug"
```

**Declared in:** [nixos/modules/services/databases/redis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/redis.nix)

## `services.redis.servers.<name>.logfile`

Specify the log file name. Also 'stdout' can be used to force Redis to log on the standard output.

**Type:** `string`

**Default:**

```nix
"/dev/null"
```

**Example:**

```nix
"/var/log/redis.log"
```

**Declared in:** [nixos/modules/services/databases/redis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/redis.nix)

## `services.redis.servers.<name>.masterAuth`

If the master is password protected (using the requirePass configuration) it is possible to tell the slave to authenticate before starting the replication synchronization process, otherwise the master will refuse the slave request. (STORED PLAIN TEXT, WORLD-READABLE IN NIX STORE)

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/databases/redis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/redis.nix)

## `services.redis.servers.<name>.masterAuthFile`

File with password for the master user.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/keys/redis-master-password"
```

**Declared in:** [nixos/modules/services/databases/redis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/redis.nix)

## `services.redis.servers.<name>.masterUser`

If the master is password protected via ACLs this option can be used to specify the Redis user that is used by replicas.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/databases/redis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/redis.nix)

## `services.redis.servers.<name>.maxclients`

Set the max number of connected clients at the same time.

**Type:** `signed integer`

**Default:**

```nix
10000
```

**Declared in:** [nixos/modules/services/databases/redis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/redis.nix)

## `services.redis.servers.<name>.openFirewall`

Whether to open ports in the firewall for the server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/databases/redis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/redis.nix)

## `services.redis.servers.<name>.port`

The TCP port to accept connections. If port 0 is specified Redis will not listen on a TCP socket.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
if name == "" then 6379 else 0
```

**Declared in:** [nixos/modules/services/databases/redis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/redis.nix)

## `services.redis.servers.<name>.requirePass`

Password for database (STORED PLAIN TEXT, WORLD-READABLE IN NIX STORE). Use requirePassFile to store it outside of the nix store in a dedicated file.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"letmein!"
```

**Declared in:** [nixos/modules/services/databases/redis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/redis.nix)

## `services.redis.servers.<name>.requirePassFile`

File with password for the database.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/keys/redis-password"
```

**Declared in:** [nixos/modules/services/databases/redis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/redis.nix)

## `services.redis.servers.<name>.save`

The schedule in which data is persisted to disk, represented as a list of lists where the first element represent the amount of seconds and the second the number of changes.

If set to the empty list (`[]`) then RDB persistence will be disabled (useful if you are using AOF or don't want any persistence).

**Type:** `list of list of signed integer`

**Default:**

```nix
[
  [
    900
    1
  ]
  [
    300
    10
  ]
  [
    60
    10000
  ]
]
```

**Declared in:** [nixos/modules/services/databases/redis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/redis.nix)

## `services.redis.servers.<name>.sentinelAuthPassFile`

File with password for connecting to other Sentinel instances.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/keys/sentinel-password"
```

**Declared in:** [nixos/modules/services/databases/redis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/redis.nix)

## `services.redis.servers.<name>.sentinelAuthUser`

The username to use to monitor a master from Sentinel.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/databases/redis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/redis.nix)

## `services.redis.servers.<name>.sentinelMasterHost`

The IP address (recommended) or hostname of the Redis master that Sentinel will monitor.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/databases/redis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/redis.nix)

## `services.redis.servers.<name>.sentinelMasterName`

The master name of the Redis master that Sentinel will monitor.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/databases/redis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/redis.nix)

## `services.redis.servers.<name>.sentinelMasterPort`

The TCP port of the Redis master that Sentinel will monitor.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/databases/redis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/redis.nix)

## `services.redis.servers.<name>.sentinelMasterQuorum`

The Sentinel quorum (minimum number of Sentinel nodes online for failover)

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/databases/redis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/redis.nix)

## `services.redis.servers.<name>.settings`

Redis configuration. Refer to <https://redis.io/topics/config> for details on supported values.

**Type:** `attribute set of (boolean or signed integer or string or list of string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  loadmodule = [ "/path/to/my_module.so" "/path/to/other_module.so" ];
}
```

**Declared in:** [nixos/modules/services/databases/redis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/redis.nix)

## `services.redis.servers.<name>.slaveOf`

IP and port to which this redis instance acts as a slave.

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Example:**

```nix
{
  ip = "192.168.1.100";
  port = 6379;
}
```

**Declared in:** [nixos/modules/services/databases/redis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/redis.nix)

## `services.redis.servers.<name>.slaveOf.ip`

IP of the Redis master

**Type:** `string`

**Example:**

```nix
"192.168.1.100"
```

**Declared in:** [nixos/modules/services/databases/redis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/redis.nix)

## `services.redis.servers.<name>.slaveOf.port`

port of the Redis master

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
6379
```

**Declared in:** [nixos/modules/services/databases/redis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/redis.nix)

## `services.redis.servers.<name>.slowLogLogSlowerThan`

Log queries whose execution take longer than X in milliseconds.

**Type:** `signed integer`

**Default:**

```nix
10000
```

**Example:**

```nix
1000
```

**Declared in:** [nixos/modules/services/databases/redis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/redis.nix)

## `services.redis.servers.<name>.slowLogMaxLen`

Maximum number of items to keep in slow log.

**Type:** `signed integer`

**Default:**

```nix
128
```

**Declared in:** [nixos/modules/services/databases/redis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/redis.nix)

## `services.redis.servers.<name>.syslog`

Enable logging to the system logger.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/databases/redis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/redis.nix)

## `services.redis.servers.<name>.unixSocket`

The path to the socket to bind to.

**Type:** `null or absolute path`

**Default:**

```nix
if name == "" then "/run/redis/redis.sock" else "/run/redis-${name}/redis.sock"
```

**Declared in:** [nixos/modules/services/databases/redis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/redis.nix)

## `services.redis.servers.<name>.unixSocketPerm`

Change permissions for the socket

**Type:** `signed integer`

**Default:**

```nix
660
```

**Example:**

```nix
600
```

**Declared in:** [nixos/modules/services/databases/redis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/redis.nix)

## `services.redis.servers.<name>.user`

User account under which this instance of redis-server runs.

> **Note:** If left as the default value this user will automatically be created on system activation, otherwise you are responsible for ensuring the user exists before the redis service starts.

**Type:** `string`

**Default:**

```nix
if name == "" then "redis" else "redis-${name}"
```

**Declared in:** [nixos/modules/services/databases/redis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/redis.nix)

## `services.redis.vmOverCommit`

Whether to enable set `vm.overcommit_memory` sysctl to 1 (Suggested for Background Saving: <https://redis.io/docs/get-started/faq/>) .

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/databases/redis.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/redis.nix)
