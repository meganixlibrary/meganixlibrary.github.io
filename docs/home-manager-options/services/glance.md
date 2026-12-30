---
title: "services.glance"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/glance.html"
license: "MIT"
options: 3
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

**Declared in:** [home-manager/modules/services/glance.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/glance.nix)

## `services.glance.package`

The glance package to use.

**Type:** `package`

**Default:**

```nix
pkgs.glance
```

**Declared in:** [home-manager/modules/services/glance.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/glance.nix)

## `services.glance.settings`

Configuration written to a yaml file that is read by glance. See <https://github.com/glanceapp/glance/blob/main/docs/configuration.md> for more.

These settings are written to the world-readable Nix store, so avoid putting passwords, API tokens, or authentication secret keys here. Glance's [runtime secret substitution](https://github.com/glanceapp/glance/blob/main/docs/configuration.md#other-ways-of-providing-tokenspasswordssecrets) can read them from environment variables or secret files outside the Nix store instead.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{
  pages = [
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
  ];
}
```

**Example:**

```nix
{
  pages = [
    {
      columns = [
        {
          size = "full";
          widgets = [
            {
              type = "calendar";
            }
            {
              location = "London, United Kingdom";
              type = "weather";
            }
          ];
        }
      ];
      name = "Home";
    }
  ];
  server = {
    port = 5678;
  };
}
```

**Declared in:** [home-manager/modules/services/glance.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/glance.nix)
