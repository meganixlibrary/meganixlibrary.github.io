---
title: "services.xrdp"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.xrdp"
license: "MIT"
options: 10
---

# services.xrdp

## `services.xrdp.enable`

Whether to enable xrdp, the Remote Desktop Protocol server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/xrdp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/xrdp.nix)

## `services.xrdp.package`

The xrdp package to use.

**Type:** `package`

**Default:**

```nix
pkgs.xrdp
```

**Declared in:** [nixos/modules/services/networking/xrdp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/xrdp.nix)

## `services.xrdp.audio.enable`

Whether to enable audio support for xrdp sessions. So far it only works with PulseAudio sessions on the server side. No PipeWire support yet.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/xrdp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/xrdp.nix)

## `services.xrdp.audio.package`

The pulseaudio-module-xrdp package to use.

**Type:** `package`

**Default:**

```nix
pkgs.pulseaudio-module-xrdp
```

**Declared in:** [nixos/modules/services/networking/xrdp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/xrdp.nix)

## `services.xrdp.defaultWindowManager`

The script to run when user log in, usually a window manager, e.g. "icewm", "xfce4-session" This is per-user overridable, if file ~/startwm.sh exists it will be used instead.

**Type:** `string`

**Default:**

```nix
"xterm"
```

**Example:**

```nix
"xfce4-session"
```

**Declared in:** [nixos/modules/services/networking/xrdp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/xrdp.nix)

## `services.xrdp.extraConfDirCommands`

Extra commands to run on the default confDir derivation.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
''
  substituteInPlace $out/sesman.ini \
    --replace-fail LogLevel=INFO LogLevel=DEBUG \
    --replace-fail LogFile=/dev/null LogFile=/var/log/xrdp.log
''
```

**Declared in:** [nixos/modules/services/networking/xrdp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/xrdp.nix)

## `services.xrdp.openFirewall`

Whether to open the firewall for the specified RDP port.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/xrdp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/xrdp.nix)

## `services.xrdp.port`

Specifies on which port the xrdp daemon listens.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
3389
```

**Declared in:** [nixos/modules/services/networking/xrdp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/xrdp.nix)

## `services.xrdp.sslCert`

ssl certificate path A self-signed certificate will be generated if file not exists.

**Type:** `string`

**Default:**

```nix
"/etc/xrdp/cert.pem"
```

**Example:**

```nix
"/path/to/your/cert.pem"
```

**Declared in:** [nixos/modules/services/networking/xrdp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/xrdp.nix)

## `services.xrdp.sslKey`

ssl private key path A self-signed certificate will be generated if file not exists.

**Type:** `string`

**Default:**

```nix
"/etc/xrdp/key.pem"
```

**Example:**

```nix
"/path/to/your/key.pem"
```

**Declared in:** [nixos/modules/services/networking/xrdp.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/xrdp.nix)
