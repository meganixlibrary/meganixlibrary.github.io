---
title: "services.newt"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.newt"
license: "MIT"
options: 5
---

# services.newt

## `services.newt.enable`

Whether to enable Newt, user space tunnel client for Pangolin.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/newt.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/newt.nix)

## `services.newt.package`

The fosrl-newt package to use.

**Type:** `package`

**Default:**

```nix
pkgs.fosrl-newt
```

**Declared in:** [nixos/modules/services/networking/newt.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/newt.nix)

## `services.newt.blueprint`

Blueprint for declarative settings, see [Newt Blueprint docs](https://docs.pangolin.net/manage/blueprints#blueprints) for more information.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  proxy-resources = {
    jellyfin = {
      auth = {
        sso-enabled = true;
      };
      full-domain = "jfn.example.com";
      name = "Jellyfin";
      protocol = "http";
      targets = [
        {
          hostname = "localhost";
          method = "http";
          port = 8096;
        }
      ];
    };
  };
}
```

**Declared in:** [nixos/modules/services/networking/newt.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/newt.nix)

## `services.newt.environmentFile`

Path to a file containing sensitive environment variables for Newt. See [Client credentials](https://docs.pangolin.net/manage/clients/credentials) for more information. These will overwrite anything defined in the config. The file should contain environment-variable assignments like: NEWT_ID=2ix2t8xk22ubpfy NEWT_SECRET=nnisrfsdfc7prqsp9ewo1dvtvci50j5uiqotez00dgap0ii2

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/newt.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/newt.nix)

## `services.newt.settings`

Settings for Newt module, see [Newt CLI docs](https://github.com/fosrl/newt?tab=readme-ov-file#cli-args) for more information.

**Type:** `value coercible to CLI argument`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  endpoint = "pangolin.example.com";
  id = "8yfsghj438a20ol";
}
```

**Declared in:** [nixos/modules/services/networking/newt.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/newt.nix)
