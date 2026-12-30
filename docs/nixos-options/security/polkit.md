---
title: "security.polkit"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=security.polkit"
license: "MIT"
options: 8
---

# security.polkit

## `security.polkit.enable`

Whether to enable polkit.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/security/polkit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/polkit.nix)

## `security.polkit.enablePkexecWrapper`

Whether to enable the setuid pkexec wrapper.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/security/polkit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/polkit.nix)

## `security.polkit.package`

The polkit package to use.

**Type:** `package`

**Default:**

```nix
pkgs.polkit
```

**Declared in:** [nixos/modules/security/polkit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/polkit.nix)

## `security.polkit.adminIdentities`

Specifies which users are considered “administrators”, for those actions that require the user to authenticate as an administrator (i.e. have an `auth_admin` value). By default, this is all users in the `wheel` group.

**Type:** `list of string`

**Default:**

```nix
[
  "unix-group:wheel"
]
```

**Example:**

```nix
[
  "unix-user:alice"
  "unix-group:admin"
]
```

**Declared in:** [nixos/modules/security/polkit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/polkit.nix)

## `security.polkit.extraArgs`

List of arguments to pass to the polkitd executable.

> **Note:** To see debug logs you need to negate the default `--no-debug` setting.

**Type:** `list of string`

**Default:**

```nix
[
  "--no-debug"
  "--log-level=notice"
]
```

**Declared in:** [nixos/modules/security/polkit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/polkit.nix)

## `security.polkit.extraConfig`

Any polkit rules to be added to config (in JavaScript ;-). See: <https://www.freedesktop.org/software/polkit/docs/latest/polkit.8.html#polkit-rules>

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  /* Log authorization checks. */
  polkit.addRule(function(action, subject) {
    // Make sure to negate --no-debug in services.polkit.extraArgs: { security.polkit.extraArgs = [ "--log-level=notice" ]; }
    polkit.log("user " +  subject.user + " is attempting action " + action.id + " from PID " + subject.pid);
  });
  
  /* Allow any local user to do anything (dangerous!). */
  polkit.addRule(function(action, subject) {
    if (subject.local) return "yes";
  });
''
```

**Declared in:** [nixos/modules/security/polkit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/polkit.nix)

## `security.polkit.settings`

Options for polkitd. See `polkitd.conf(5)` for available options.

**Type:** `open submodule of attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Declared in:** [nixos/modules/security/polkit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/polkit.nix)

## `security.polkit.settings.Polkitd.ExpirationSeconds`

Expiration timeout of authenticated sessions.

**Type:** `positive integer, meaning >0`

**Default:**

```nix
300
```

**Declared in:** [nixos/modules/security/polkit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/polkit.nix)
