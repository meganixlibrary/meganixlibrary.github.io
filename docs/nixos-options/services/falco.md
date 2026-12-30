---
title: "services.falco"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.falco"
license: "MIT"
options: 4
---

# services.falco

## `services.falco.enable`

Whether to enable Falco, a runtime security tool that detects unexpected behavior from kernel events.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/falco.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/falco.nix)

## `services.falco.package`

The falco package to use.

**Type:** `package`

**Default:**

```nix
pkgs.falco
```

**Declared in:** [nixos/modules/services/security/falco.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/falco.nix)

## `services.falco.rules`

Rule files, each given as the YAML list of rules, macros and lists that Falco reads. The attribute name becomes the file name.

Files are loaded after the stock rules, in the lexical order of their names. Overrides of a stock rule or macro (`override` or `append`) must therefore come from here, not from the stock file itself. Prefix the names with a number to control the order.

See the [rules reference](https://falco.org/docs/concepts/rules/) for the format.

**Type:** `attribute set of (YAML 1.1 value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "50-local" = [
    {
      rule = "Write below /etc by a build";
      desc = "A build modified /etc";
      condition = "evt.type in (open, openat, openat2) and evt.is_open_write=true and fd.name startswith /etc/ and proc.name = nix-daemon";
      output = "Build wrote to /etc (file=%fd.name proc=%proc.name)";
      priority = "WARNING";
    }
  ];
}
```

**Declared in:** [nixos/modules/services/security/falco.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/falco.nix)

## `services.falco.settings`

Contents of `falco.yaml`. See the [configuration reference](https://falco.org/docs/reference/daemon/config-options/) for all keys.

Only what is set here is written, not the example file shipped with Falco, so a key you leave out takes Falco's built-in default. The module sets `rules_files`, `load_plugins` and `plugins` so that the stock rules and the `container` plugin are loaded. Lists you add to these are appended to them; use `lib.mkForce` to replace them.

Output goes to the journal by default. `syslog_output` and the `webserver` are disabled, since the former would log every alert twice and the latter listens on all interfaces upstream.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  json_output = true;
  priority = "warning";
  file_output = {
    enabled = true;
    filename = "/var/log/falco/events.json";
  };
}
```

**Declared in:** [nixos/modules/services/security/falco.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/falco.nix)
