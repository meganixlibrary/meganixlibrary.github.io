---
title: "power"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=power"
license: "MIT"
options: 36
---

# power

## `power.ups.enable`

Whether to enable support for Power Devices, such as Uninterruptible Power Supplies, Power Distribution Units and Solar Controllers .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/ups.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/ups.nix)

## `power.ups.package`

The nut package to use.

**Type:** `package`

**Default:**

```nix
pkgs.nut
```

**Declared in:** [nixos/modules/services/monitoring/ups.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/ups.nix)

## `power.ups.maxStartDelay`

This can be set as a global variable above your first UPS definition and it can also be set in a UPS section. This value controls how long upsdrvctl will wait for the driver to finish starting. This keeps your system from getting stuck due to a broken driver or UPS.

**Type:** `signed integer`

**Default:**

```nix
45
```

**Declared in:** [nixos/modules/services/monitoring/ups.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/ups.nix)

## `power.ups.mode`

The MODE determines which part of the NUT is to be started, and which configuration files must be modified.

The values of MODE can be:

- none: NUT is not configured, or use the Integrated Power Management, or use some external system to startup NUT components. So nothing is to be started.

- standalone: This mode address a local only configuration, with 1 UPS protecting the local system. This implies to start the 3 NUT layers (driver, upsd and upsmon) and the matching configuration files. This mode can also address UPS redundancy.

- netserver: same as for the standalone configuration, but also need some more ACLs and possibly a specific LISTEN directive in upsd.conf. Since this MODE is opened to the network, a special care should be applied to security concerns.

- netclient: this mode only requires upsmon.

**Type:** `one of "none", "standalone", "netserver", "netclient"`

**Default:**

```nix
"standalone"
```

**Declared in:** [nixos/modules/services/monitoring/ups.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/ups.nix)

## `power.ups.openFirewall`

Open ports in the firewall for `upsd`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/ups.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/ups.nix)

## `power.ups.schedulerRules`

File which contains the rules to handle UPS events.

**Type:** `string`

**Example:**

```nix
"/etc/nixos/upssched.conf"
```

**Declared in:** [nixos/modules/services/monitoring/ups.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/ups.nix)

## `power.ups.ups`

This is where you configure all the UPSes that this system will be monitoring directly. These are usually attached to serial ports, but USB devices are also supported.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/monitoring/ups.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/ups.nix)

## `power.ups.ups.<name>.description`

Description of the UPS.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/monitoring/ups.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/ups.nix)

## `power.ups.ups.<name>.directives`

List of configuration directives for this UPS.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/monitoring/ups.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/ups.nix)

## `power.ups.ups.<name>.driver`

Specify the program to run to talk to this UPS. apcsmart, bestups, and sec are some examples.

**Type:** `string`

**Declared in:** [nixos/modules/services/monitoring/ups.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/ups.nix)

## `power.ups.ups.<name>.maxStartDelay`

This can be set as a global variable above your first UPS definition and it can also be set in a UPS section. This value controls how long upsdrvctl will wait for the driver to finish starting. This keeps your system from getting stuck due to a broken driver or UPS.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/ups.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/ups.nix)

## `power.ups.ups.<name>.port`

The serial port to which your UPS is connected. `/dev/ttyS0` is usually the first port on Linux boxes, for example.

**Type:** `string`

**Declared in:** [nixos/modules/services/monitoring/ups.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/ups.nix)

## `power.ups.ups.<name>.shutdownOrder`

When you have multiple UPSes on your system, you usually need to turn them off in a certain order. upsdrvctl shuts down all the 0s, then the 1s, 2s, and so on. To exclude a UPS from the shutdown sequence, set this to -1.

**Type:** `signed integer`

**Default:**

```nix
0
```

**Declared in:** [nixos/modules/services/monitoring/ups.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/ups.nix)

## `power.ups.ups.<name>.summary`

Lines which would be added inside `ups.conf` for handling this UPS.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/monitoring/ups.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/ups.nix)

## `power.ups.upsd`

Options for the `upsd.conf` configuration file.

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/monitoring/ups.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/ups.nix)

## `power.ups.upsd.enable`

Whether to enable `upsd`.

**Type:** `boolean`

**Default:**

`true` if `mode` is one of `standalone`, `netserver`

**Declared in:** [nixos/modules/services/monitoring/ups.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/ups.nix)

## `power.ups.upsd.extraConfig`

Additional lines to add to `upsd.conf`.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/monitoring/ups.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/ups.nix)

## `power.ups.upsd.listen`

Address of the interface for `upsd` to listen on. See `upsd(8)` for details\`.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    address = "192.168.50.1";
  }
  {
    address = "::1";
    port = 5923;
  }
]
```

**Declared in:** [nixos/modules/services/monitoring/ups.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/ups.nix)

## `power.ups.upsd.listen.*.address`

Address of the interface for `upsd` to listen on. See `upsd.conf(5)` for details.

**Type:** `string`

**Declared in:** [nixos/modules/services/monitoring/ups.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/ups.nix)

## `power.ups.upsd.listen.*.port`

TCP port for `upsd` to listen on. See `upsd.conf(5)` for details.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
3493
```

**Declared in:** [nixos/modules/services/monitoring/ups.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/ups.nix)

## `power.ups.upsmon`

Options for the `upsmon.conf` configuration file.

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/monitoring/ups.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/ups.nix)

## `power.ups.upsmon.enable`

Whether to enable `upsmon`.

**Type:** `boolean`

**Default:**

`true` if `mode` is one of `standalone`, `netserver`, `netclient`

**Declared in:** [nixos/modules/services/monitoring/ups.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/ups.nix)

## `power.ups.upsmon.group`

Group for the default `nutmon` user. If the default user is created and this is not specified, a default group will be created.

**Type:** `string`

**Default:**

```nix
"nutmon"
```

**Declared in:** [nixos/modules/services/monitoring/ups.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/ups.nix)

## `power.ups.upsmon.monitor`

Set of UPS to monitor. See `upsmon.conf(5)` for details.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/monitoring/ups.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/ups.nix)

## `power.ups.upsmon.monitor.<name>.passwordFile`

The full path to a file containing the password from `upsd.users` for accessing this UPS. The password file is read on service start. See `upsmon.conf(5)` for details.

**Type:** `string`

**Default:**

power.ups.users.\${user}.passwordFile

**Declared in:** [nixos/modules/services/monitoring/ups.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/ups.nix)

## `power.ups.upsmon.monitor.<name>.powerValue`

Number of power supplies that the UPS feeds on this system. See `upsmon.conf` for details.

**Type:** `signed integer`

**Default:**

```nix
1
```

**Declared in:** [nixos/modules/services/monitoring/ups.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/ups.nix)

## `power.ups.upsmon.monitor.<name>.system`

Identifier of the UPS to monitor, in this form: `<upsname>[@<hostname>[:<port>]]` See `upsmon.conf(5)` for details.

**Type:** `string`

**Default:**

```nix
"‹name›"
```

**Declared in:** [nixos/modules/services/monitoring/ups.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/ups.nix)

## `power.ups.upsmon.monitor.<name>.type`

The relationship with `upsd`. See `upsmon.conf(5)` for details.

**Type:** `string`

**Default:**

```nix
"master"
```

**Declared in:** [nixos/modules/services/monitoring/ups.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/ups.nix)

## `power.ups.upsmon.monitor.<name>.user`

Username from `upsd.users` for accessing this UPS. See `upsmon.conf(5)` for details.

**Type:** `string`

**Declared in:** [nixos/modules/services/monitoring/ups.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/ups.nix)

## `power.ups.upsmon.settings`

Additional settings to add to `upsmon.conf`.

**Type:** `attribute set of (atom (null, bool, int, float or string) or list of non-empty (list of (atom (null, bool, int, float or string))))`

**Default:**

```nix
{
  MINSUPPLIES = 1;
  MONITOR = <generated from config.power.ups.upsmon.monitor>
  NOTIFYCMD = "${cfg.package}/bin/upssched";
  POWERDOWNFLAG = "/run/killpower";
  SHUTDOWNCMD = "${config.systemd.package}/bin/shutdown now";
}
```

**Example:**

```nix
{
  MINSUPPLIES = 2;
  NOTIFYFLAG = [
    [ "ONLINE" "SYSLOG+EXEC" ]
    [ "ONBATT" "SYSLOG+EXEC" ]
  ];
}
```

**Declared in:** [nixos/modules/services/monitoring/ups.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/ups.nix)

## `power.ups.upsmon.user`

User to run `upsmon` as. `upsmon.conf` will have its owner set to this user. If not specified, a default user will be created.

**Type:** `string`

**Default:**

```nix
"nutmon"
```

**Declared in:** [nixos/modules/services/monitoring/ups.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/ups.nix)

## `power.ups.users`

Users that can access upsd. See `upsd.users(5)`.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/monitoring/ups.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/ups.nix)

## `power.ups.users.<name>.actions`

Allow the user to do certain things with upsd. See `upsd.users(5)` for details.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/monitoring/ups.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/ups.nix)

## `power.ups.users.<name>.instcmds`

Let the user initiate specific instant commands. Use "ALL" to grant all commands automatically. For the full list of what your UPS supports, use "upscmd -l". See `upsd.users(5)` for details.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/monitoring/ups.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/ups.nix)

## `power.ups.users.<name>.passwordFile`

The full path to a file that contains the user's (clear text) password. The password file is read on service start.

**Type:** `string`

**Declared in:** [nixos/modules/services/monitoring/ups.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/ups.nix)

## `power.ups.users.<name>.upsmon`

Add the necessary actions for a upsmon process to work. See `upsd.users(5)` for details.

**Type:** `null or one of "primary", "secondary"`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/ups.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/ups.nix)
