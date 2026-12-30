---
title: "services.getty"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.getty"
license: "MIT"
options: 8
---

# services.getty

## `services.getty.enable`

Include getty in the system.

getty is quiescent until called into action and does not have runtime costs if it is not used. The benefit of disabling it is in reducing closure size.

Disabling getty means that console login may not be possible, `machinectl shell` and `login` may not work, and other ills. It is only recommended for lights-out, headless containers, appliances, and similar configurations not meant for any human interaction ever.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/ttys/getty.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/ttys/getty.nix)

## `services.getty.autologinOnce`

If enabled the automatic login will only happen in the first tty once per boot. This can be useful to avoid retyping the account password on systems with full disk encrypted.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/ttys/getty.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/ttys/getty.nix)

## `services.getty.autologinUser`

Username of the account that will be automatically logged in at the console. If unspecified, a login prompt is shown as usual.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/ttys/getty.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/ttys/getty.nix)

## `services.getty.extraArgs`

Additional arguments passed to agetty.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--nohostname"
]
```

**Declared in:** [nixos/modules/services/ttys/getty.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/ttys/getty.nix)

## `services.getty.greetingLine`

Welcome line printed by agetty. The default shows current NixOS version label, machine type and tty.

**Type:** `string`

**Declared in:** [nixos/modules/services/ttys/getty.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/ttys/getty.nix)

## `services.getty.helpLine`

Help line printed by agetty below the welcome line. Used by the installation CD to give some hints on how to proceed.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/ttys/getty.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/ttys/getty.nix)

## `services.getty.loginOptions`

Template for arguments to be passed to `login(1)`.

See `agetty(1)` for details, including security considerations. If unspecified, agetty will not be invoked with a `--login-options` option.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"-h darkstar -- \\u"
```

**Declared in:** [nixos/modules/services/ttys/getty.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/ttys/getty.nix)

## `services.getty.loginProgram`

Path to the login binary executed by agetty.

**Type:** `absolute path`

**Default:**

```nix
"${pkgs.shadow}/bin/login"
```

**Declared in:** [nixos/modules/services/ttys/getty.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/ttys/getty.nix)
