---
title: "services.munin-cron"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.munin-cron"
license: "MIT"
options: 4
---

# services.munin-cron

## `services.munin-cron.enable`

Enable munin-cron. Takes care of all heavy lifting to collect data from nodes and draws graphs to html. Runs munin-update, munin-limits, munin-graphs and munin-html in that order.

HTML output is in `/var/www/munin/`, configure your favourite webserver to serve static files.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/munin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/munin.nix)

## `services.munin-cron.extraCSS`

Custom styling for the HTML that munin-cron generates. This will be appended to the CSS files used by munin-cron and will thus take precedence over the builtin styles.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  /* A simple dark theme. */
  html, body { background: #222222; }
  #header, #footer { background: #333333; }
  img.i, img.iwarn, img.icrit, img.iunkn {
    filter: invert(100%) hue-rotate(-30deg);
  }
''
```

**Declared in:** [nixos/modules/services/monitoring/munin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/munin.nix)

## `services.munin-cron.extraGlobalConfig`

`munin.conf` extra global configuration. See <https://guide.munin-monitoring.org/en/latest/reference/munin.conf.html>. Useful to setup notifications, see <https://guide.munin-monitoring.org/en/latest/tutorial/alert.html>

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  contact.email.command mail -s "Munin notification for ''${var:host}" someone@example.com
''
```

**Declared in:** [nixos/modules/services/monitoring/munin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/munin.nix)

## `services.munin-cron.hosts`

Definitions of hosts of nodes to collect data from. Needs at least one host for cron to succeed. See <https://guide.munin-monitoring.org/en/latest/reference/munin.conf.html>

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  [${config.networking.hostName}]
  address localhost
''
```

**Declared in:** [nixos/modules/services/monitoring/munin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/munin.nix)
