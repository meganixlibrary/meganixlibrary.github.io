---
title: "services.smokeping"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.smokeping"
license: "MIT"
options: 22
---

# services.smokeping

## `services.smokeping.enable`

Whether to enable smokeping service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/smokeping.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/smokeping.nix)

## `services.smokeping.package`

The smokeping package to use.

**Type:** `package`

**Default:**

```nix
pkgs.smokeping
```

**Declared in:** [nixos/modules/services/networking/smokeping.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/smokeping.nix)

## `services.smokeping.alertConfig`

Configuration for alerts.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
''
  to = root@localhost
  from = smokeping@localhost
''
```

**Example:**

```nix
''
  to = alertee@address.somewhere
  from = smokealert@company.xy
  
  +someloss
  type = loss
  # in percent
  pattern = >0%,*12*,>0%,*12*,>0%
  comment = loss 3 times  in a row;
''
```

**Declared in:** [nixos/modules/services/networking/smokeping.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/smokeping.nix)

## `services.smokeping.cgiUrl`

URL to the smokeping cgi.

**Type:** `string`

**Default:**

```nix
"http://${hostName}/smokeping.cgi"
```

**Example:**

```nix
"https://somewhere.example.com/smokeping.cgi"
```

**Declared in:** [nixos/modules/services/networking/smokeping.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/smokeping.nix)

## `services.smokeping.config`

Full smokeping config supplied by the user. Overrides and replaces any other configuration supplied.

**Type:** `null or strings concatenated with "\n"`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/smokeping.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/smokeping.nix)

## `services.smokeping.databaseConfig`

Configure the ping frequency and retention of the rrd files. Once set, changing the interval will require deletion or migration of all the collected data.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
''
  step     = 300
  pings    = 20
  # consfn mrhb steps total
  AVERAGE  0.5   1  1008
  AVERAGE  0.5  12  4320
      MIN  0.5  12  4320
      MAX  0.5  12  4320
  AVERAGE  0.5 144   720
      MAX  0.5 144   720
      MIN  0.5 144   720
  
''
```

**Example:**

```nix
''
  # near constant pings.
  step     = 30
  pings    = 20
  # consfn mrhb steps total
  AVERAGE  0.5   1  10080
  AVERAGE  0.5  12  43200
      MIN  0.5  12  43200
      MAX  0.5  12  43200
  AVERAGE  0.5 144   7200
      MAX  0.5 144   7200
      MIN  0.5 144   7200
''
```

**Declared in:** [nixos/modules/services/networking/smokeping.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/smokeping.nix)

## `services.smokeping.extraConfig`

Any additional customization not already included.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/smokeping.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/smokeping.nix)

## `services.smokeping.host`

Host/IP to bind to for the web server.

Setting it to `null` skips passing the -h option to thttpd, which makes it bind to all interfaces.

**Type:** `null or string`

**Default:**

```nix
"localhost"
```

**Example:**

```nix
"192.0.2.1"
```

**Declared in:** [nixos/modules/services/networking/smokeping.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/smokeping.nix)

## `services.smokeping.hostName`

DNS name for the urls generated in the cgi.

**Type:** `string`

**Default:**

```nix
config.networking.fqdn
```

**Example:**

```nix
"somewhere.example.com"
```

**Declared in:** [nixos/modules/services/networking/smokeping.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/smokeping.nix)

## `services.smokeping.imgUrl`

Base url for images generated in the cgi.

The default is a relative URL to ensure it works also when e.g. forwarding the GUI port via SSH.

**Type:** `string`

**Default:**

```nix
"cache"
```

**Example:**

```nix
"https://somewhere.example.com/cache"
```

**Declared in:** [nixos/modules/services/networking/smokeping.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/smokeping.nix)

## `services.smokeping.linkStyle`

DNS name for the urls generated in the cgi.

**Type:** `one of "original", "absolute", "relative"`

**Default:**

```nix
"relative"
```

**Example:**

```nix
"absolute"
```

**Declared in:** [nixos/modules/services/networking/smokeping.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/smokeping.nix)

## `services.smokeping.mailHost`

Use this SMTP server to send alerts

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/networking/smokeping.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/smokeping.nix)

## `services.smokeping.owner`

Real name of the owner of the instance

**Type:** `string`

**Default:**

```nix
"nobody"
```

**Example:**

```nix
"Bob Foobawr"
```

**Declared in:** [nixos/modules/services/networking/smokeping.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/smokeping.nix)

## `services.smokeping.ownerEmail`

Email contact for owner

**Type:** `string`

**Default:**

```nix
"no-reply@${hostName}"
```

**Example:**

```nix
"no-reply@yourdomain.com"
```

**Declared in:** [nixos/modules/services/networking/smokeping.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/smokeping.nix)

## `services.smokeping.presentationConfig`

presentation graph style

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
''
  + charts
  menu = Charts
  title = The most interesting destinations
  ++ stddev
  sorter = StdDev(entries=>4)
  title = Top Standard Deviation
  menu = Std Deviation
  format = Standard Deviation %f
  ++ max
  sorter = Max(entries=>5)
  title = Top Max Roundtrip Time
  menu = by Max
  format = Max Roundtrip Time %f seconds
  ++ loss
  sorter = Loss(entries=>5)
  title = Top Packet Loss
  menu = Loss
  format = Packets Lost %f
  ++ median
  sorter = Median(entries=>5)
  title = Top Median Roundtrip Time
  menu = by Median
  format = Median RTT %f seconds
  + overview
  width = 600
  height = 50
  range = 10h
  + detail
  width = 600
  height = 200
  unison_tolerance = 2
  "Last 3 Hours"    3h
  "Last 30 Hours"   30h
  "Last 10 Days"    10d
  "Last 360 Days"   360d
''
```

**Declared in:** [nixos/modules/services/networking/smokeping.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/smokeping.nix)

## `services.smokeping.presentationTemplate`

Default page layout for the web UI.

**Type:** `string`

**Default:**

```nix
"${pkgs.smokeping}/etc/basepage.html.dist"
```

**Declared in:** [nixos/modules/services/networking/smokeping.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/smokeping.nix)

## `services.smokeping.probeConfig`

Probe configuration

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
''
  + FPing
  binary = ${config.security.wrapperDir}/fping
''
```

**Declared in:** [nixos/modules/services/networking/smokeping.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/smokeping.nix)

## `services.smokeping.sendmail`

Use this sendmail compatible script to deliver alerts

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/wrappers/bin/sendmail"
```

**Declared in:** [nixos/modules/services/networking/smokeping.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/smokeping.nix)

## `services.smokeping.smokeMailTemplate`

Specify the smokemail template for alerts.

**Type:** `string`

**Default:**

```nix
"${package}/etc/smokemail.dist"
```

**Declared in:** [nixos/modules/services/networking/smokeping.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/smokeping.nix)

## `services.smokeping.targetConfig`

Target configuration

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
''
  probe = FPing
  menu = Top
  title = Network Latency Grapher
  remark = Welcome to the SmokePing website of xxx Company. \
           Here you will learn all about the latency of our network.
  + Local
  menu = Local
  title = Local Network
  ++ LocalMachine
  menu = Local Machine
  title = This host
  host = localhost
''
```

**Declared in:** [nixos/modules/services/networking/smokeping.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/smokeping.nix)

## `services.smokeping.user`

User that runs smokeping and (optionally) thttpd. A group of the same name will be created as well.

**Type:** `string`

**Default:**

```nix
"smokeping"
```

**Declared in:** [nixos/modules/services/networking/smokeping.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/smokeping.nix)

## `services.smokeping.webService`

Enable a smokeping web interface

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/smokeping.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/smokeping.nix)
