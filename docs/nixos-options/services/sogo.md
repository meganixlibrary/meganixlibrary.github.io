---
title: "services.sogo"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.sogo"
license: "MIT"
options: 7
---

# services.sogo

## `services.sogo.enable`

Whether to enable SOGo groupware.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/sogo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/sogo.nix)

## `services.sogo.configReplaces`

Replacement-filepath mapping for sogo.conf. Every key is replaced with the contents of the file specified as value.

In the example, every occurrence of LDAP_BINDPW will be replaced with the text of the specified file.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  LDAP_BINDPW = "/var/lib/secrets/sogo/ldappw";
}
```

**Declared in:** [nixos/modules/services/web-apps/sogo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/sogo.nix)

## `services.sogo.ealarmsCredFile`

Optional path to a credentials file for email alarms

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/sogo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/sogo.nix)

## `services.sogo.extraConfig`

Extra sogo.conf configuration lines

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/web-apps/sogo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/sogo.nix)

## `services.sogo.language`

Language of SOGo

**Type:** `string`

**Default:**

```nix
"English"
```

**Declared in:** [nixos/modules/services/web-apps/sogo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/sogo.nix)

## `services.sogo.timezone`

Timezone of your SOGo instance

**Type:** `string`

**Example:**

```nix
"America/Montreal"
```

**Declared in:** [nixos/modules/services/web-apps/sogo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/sogo.nix)

## `services.sogo.vhostName`

Name of the nginx vhost

**Type:** `string`

**Default:**

```nix
"sogo"
```

**Declared in:** [nixos/modules/services/web-apps/sogo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/sogo.nix)
