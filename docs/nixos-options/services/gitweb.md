---
title: "services.gitweb"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.gitweb"
license: "MIT"
options: 8
---

# services.gitweb

## `services.gitweb.extraConfig`

Verbatim configuration text appended to the generated gitweb.conf file.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  $feature{'highlight'}{'default'} = [1];
  $feature{'ctags'}{'default'} = [1];
  $feature{'avatar'}{'default'} = ['gravatar'];
''
```

**Declared in:** [nixos/modules/services/misc/gitweb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitweb.nix)

## `services.gitweb.gitwebTheme`

Use an alternative theme for gitweb, strongly inspired by GitHub.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/gitweb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitweb.nix)

## `services.gitweb.nginx.enable`

If true, enable gitweb in nginx.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/gitweb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitweb.nix)

## `services.gitweb.nginx.group`

Group that the CGI process will belong to. (Set to `config.services.gitolite.group` if you are using gitolite.)

**Type:** `string`

**Default:**

```nix
"nginx"
```

**Declared in:** [nixos/modules/services/misc/gitweb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitweb.nix)

## `services.gitweb.nginx.location`

Location to serve gitweb on.

**Type:** `string`

**Default:**

```nix
"/gitweb"
```

**Declared in:** [nixos/modules/services/misc/gitweb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitweb.nix)

## `services.gitweb.nginx.user`

Existing user that the CGI process will belong to. (Default almost surely will do.)

**Type:** `string`

**Default:**

```nix
"nginx"
```

**Declared in:** [nixos/modules/services/misc/gitweb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitweb.nix)

## `services.gitweb.nginx.virtualHost`

VirtualHost to serve gitweb on. Default is catch-all.

**Type:** `string`

**Default:**

```nix
"_"
```

**Declared in:** [nixos/modules/services/misc/gitweb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitweb.nix)

## `services.gitweb.projectroot`

Path to git projects (bare repositories) that should be served by gitweb. Must not end with a slash.

**Type:** `absolute path`

**Default:**

```nix
"/srv/git"
```

**Declared in:** [nixos/modules/services/misc/gitweb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gitweb.nix)
