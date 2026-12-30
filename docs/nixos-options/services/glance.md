---
title: "services.glance"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.glance"
license: "MIT"
options: 8
---

# services.glance

## `services.glance.enable`

Whether to enable glance.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/glance.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/glance.nix)

## `services.glance.package`

The glance package to use.

**Type:** `package`

**Default:**

```nix
pkgs.glance
```

**Declared in:** [nixos/modules/services/web-apps/glance.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/glance.nix)

## `services.glance.environmentFile`

Path to an environment file as defined in [`systemd.exec(5)`](https://www.freedesktop.org/software/systemd/man/systemd.exec.html).

See upstream documentation <https://github.com/glanceapp/glance/blob/main/docs/configuration.md#environment-variables>.

Example content of the file:

```
TIMEZONE=Europe/Paris
```

Example `services.glance.settings.pages` configuration:

```nix
  [
    {
      name = "Home";
      columns = [
        {
          size = "full";
          widgets = [
            {
              type = "clock";
              timezone = "\${TIMEZONE}";
              label = "Local Time";
            }
          ];
        }
      ];
    }
  ];
```

Note that when using Glance's `${ENV_VAR}` syntax in Nix, you need to escape it as follows: use `\${ENV_VAR}` in `"` strings and `''${ENV_VAR}` in `''` strings.

Alternatively, you can put each secret in it's own file, see `services.glance.settings`.

**Type:** `null or absolute path`

**Default:**

```nix
"/dev/null"
```

**Example:**

```nix
"/var/lib/secrets/glance"
```

**Declared in:** [nixos/modules/services/web-apps/glance.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/glance.nix)

## `services.glance.openFirewall`

Whether to open the firewall for Glance. This adds `services.glance.settings.server.port` to `networking.firewall.allowedTCPPorts`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/glance.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/glance.nix)

## `services.glance.settings`

Configuration written to a yaml file that is read by glance. See <https://github.com/glanceapp/glance/blob/main/docs/configuration.md> for more.

Settings containing secret data should be set to an attribute set with this format: `{ _secret = "/path/to/secret"; }`. See the example in `services.glance.settings.pages` at the weather widget with a location secret to get a better picture of this.

Alternatively, you can use a single file with environment variables, see `services.glance.environmentFile`.

**Type:** `open submodule of (YAML 1.1 value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/glance.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/glance.nix)

## `services.glance.settings.pages`

List of pages to be present on the dashboard.

See <https://github.com/glanceapp/glance/blob/main/docs/configuration.md#pages--columns>

**Type:** `YAML 1.1 value`

**Default:**

```nix
[
  {
    columns = [
      {
        size = "full";
        widgets = [
          {
            type = "calendar";
          }
        ];
      }
    ];
    name = "Calendar";
  }
]
```

**Example:**

```nix
[
  {
    columns = [
      {
        size = "full";
        widgets = [
          {
            type = "calendar";
          }
          {
            location = {
              _secret = "/var/lib/secrets/glance/location";
            };
            type = "weather";
          }
        ];
      }
    ];
    name = "Home";
  }
]
```

**Declared in:** [nixos/modules/services/web-apps/glance.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/glance.nix)

## `services.glance.settings.server.host`

Glance bind address

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Example:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/web-apps/glance.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/glance.nix)

## `services.glance.settings.server.port`

Glance port to listen on

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8080
```

**Example:**

```nix
5678
```

**Declared in:** [nixos/modules/services/web-apps/glance.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/glance.nix)
