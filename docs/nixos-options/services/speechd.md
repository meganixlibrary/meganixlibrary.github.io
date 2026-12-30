---
title: "services.speechd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.speechd"
license: "MIT"
options: 5
---

# services.speechd

## `services.speechd.enable`

Whether to enable speech-dispatcher speech synthesizer daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/accessibility/speechd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/accessibility/speechd.nix)

## `services.speechd.package`

The speechd package to use.

**Type:** `package`

**Default:**

```nix
pkgs.speechd
```

**Declared in:** [nixos/modules/services/accessibility/speechd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/accessibility/speechd.nix)

## `services.speechd.clients`

Client specific configuration.

**Type:** `open submodule of attribute set of strings concatenated with "\n"`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  emacs = ''
    BeginClient "emacs:*"
    # Example:
    #   DefaultPunctuationMode "some"
    EndClient
  '';
}
```

**Declared in:** [nixos/modules/services/accessibility/speechd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/accessibility/speechd.nix)

## `services.speechd.config`

System wide configuration file for Speech Dispatcher. This will be used if no user configuration file is found.

**Type:** `null or strings concatenated with "\n"`

**Default:**

```nix
null
```

**Example:**

```nix
''
  AddModule "module_name" "module_binary" "module_config"
''
```

**Declared in:** [nixos/modules/services/accessibility/speechd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/accessibility/speechd.nix)

## `services.speechd.modules`

Configuration files of output modules.

**Type:** `open submodule of attribute set of strings concatenated with "\n"`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  generic-epos = ''
    AddVoice        "cs"  "male1"   "kadlec"
    AddVoice        "sk"  "male1"   "bob"
  '';
}
```

**Declared in:** [nixos/modules/services/accessibility/speechd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/accessibility/speechd.nix)
