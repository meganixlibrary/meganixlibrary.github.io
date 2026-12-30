---
title: "security.wrappers"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=security.wrappers"
license: "MIT"
options: 10
---

# security.wrappers

## `security.wrappers`

This option effectively allows adding setuid/setgid bits, capabilities, changing file ownership and permissions of a program without directly modifying it. This works by creating a wrapper program in a directory (not configurable), which is then added to the shell `PATH`. Source programs are required to be ELF executables.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  # a setuid root program
  doas =
    { setuid = true;
      owner = "root";
      group = "root";
      source = "${pkgs.doas}/bin/doas";
    };

  # a setgid program
  locate =
    { setgid = true;
      owner = "root";
      group = "mlocate";
      source = "${pkgs.locate}/bin/locate";
    };

  # a program with the CAP_NET_RAW capability
  ping =
    { owner = "root";
      group = "root";
      capabilities = "cap_net_raw+ep";
      source = "${pkgs.iputils.out}/bin/ping";
    };
}
```

**Declared in:** [nixos/modules/security/wrappers/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/wrappers/default.nix)

## `security.wrappers.<name>.enable`

Whether to enable the wrapper.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/security/wrappers/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/wrappers/default.nix)

## `security.wrappers.<name>.capabilities`

A comma-separated list of capability clauses to be given to the wrapper program. The format for capability clauses is described in the “TEXTUAL REPRESENTATION” section of the `cap_from_text(3)` manual page. For a list of capabilities supported by the system, check the `capabilities(7)` manual page.

> **Note:** `cap_setpcap`, which is required for the wrapper program to be able to raise caps into the Ambient set is NOT raised to the Ambient set so that the real program cannot modify its own capabilities!! This may be too restrictive for cases in which the real program needs cap_setpcap but it at least leans on the side security paranoid vs. too relaxed.

**Type:** `strings concatenated with ","`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/security/wrappers/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/wrappers/default.nix)

## `security.wrappers.<name>.group`

The group of the wrapper program.

**Type:** `string`

**Declared in:** [nixos/modules/security/wrappers/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/wrappers/default.nix)

## `security.wrappers.<name>.owner`

The owner of the wrapper program.

**Type:** `string`

**Declared in:** [nixos/modules/security/wrappers/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/wrappers/default.nix)

## `security.wrappers.<name>.permissions`

The permissions of the wrapper program. The format is that of a symbolic or numeric file mode understood by `chmod`.

**Type:** `file mode string`

**Default:**

```nix
"u+rx,g+x,o+x"
```

**Example:**

```nix
"a+rx"
```

**Declared in:** [nixos/modules/security/wrappers/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/wrappers/default.nix)

## `security.wrappers.<name>.program`

The name of the wrapper program. Defaults to the attribute name.

**Type:** `null or string`

**Default:**

```nix
"‹name›"
```

**Declared in:** [nixos/modules/security/wrappers/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/wrappers/default.nix)

## `security.wrappers.<name>.setgid`

Whether to add the setgid bit the wrapper program.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/security/wrappers/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/wrappers/default.nix)

## `security.wrappers.<name>.setuid`

Whether to add the setuid bit the wrapper program.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/security/wrappers/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/wrappers/default.nix)

## `security.wrappers.<name>.source`

The absolute path to the program to be wrapped. This must be an ELF executable.

**Type:** `absolute path`

**Declared in:** [nixos/modules/security/wrappers/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/wrappers/default.nix)
