---
title: "services.pipewire"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.pipewire"
license: "MIT"
options: 24
---

# services.pipewire

## `services.pipewire.enable`

Whether to enable PipeWire service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/desktops/pipewire/pipewire.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/pipewire/pipewire.nix)

## `services.pipewire.package`

The pipewire package to use.

**Type:** `package`

**Default:**

```nix
pkgs.pipewire
```

**Declared in:** [nixos/modules/services/desktops/pipewire/pipewire.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/pipewire/pipewire.nix)

## `services.pipewire.alsa.enable`

Whether to enable ALSA support.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/desktops/pipewire/pipewire.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/pipewire/pipewire.nix)

## `services.pipewire.alsa.support32Bit`

Whether to enable 32-bit ALSA support on 64-bit systems.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/desktops/pipewire/pipewire.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/pipewire/pipewire.nix)

## `services.pipewire.audio.enable`

Whether to use PipeWire as the primary sound server

**Type:** `boolean`

**Default:**

```nix
config.services.pipewire.alsa.enable || config.services.pipewire.jack.enable || config.services.pipewire.pulse.enable
```

**Declared in:** [nixos/modules/services/desktops/pipewire/pipewire.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/pipewire/pipewire.nix)

## `services.pipewire.configPackages`

List of packages that provide PipeWire configuration, in the form of `share/pipewire/*/*.conf` files.

LV2/LADSPA dependencies will be picked up from config packages automatically via `passthru.requiredLv2Packages`/`passthru.requiredLadspaPackages`.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  (pkgs.writeTextDir "share/pipewire/pipewire.conf.d/10-loopback.conf" ''
    context.modules = [
    {   name = libpipewire-module-loopback
        args = {
          node.description = "Scarlett Focusrite Line 1"
          capture.props = {
              audio.position = [ FL ]
              stream.dont-remix = true
              node.target = "alsa_input.usb-Focusrite_Scarlett_Solo_USB_Y7ZD17C24495BC-00.analog-stereo"
              node.passive = true
          }
          playback.props = {
              node.name = "SF_mono_in_1"
              media.class = "Audio/Source"
              audio.position = [ MONO ]
          }
        }
    }
    ]
  '')
]
```

**Declared in:** [nixos/modules/services/desktops/pipewire/pipewire.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/pipewire/pipewire.nix)

## `services.pipewire.extraConfig.client`

Additional configuration for the PipeWire client library, used by most applications.

Every item in this attrset becomes a separate drop-in file in `/etc/pipewire/client.conf.d`.

See the [PipeWire wiki](https://gitlab.freedesktop.org/pipewire/pipewire/-/wikis/Config-client) for examples.

**Type:** `attribute set of (JSON value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "10-no-resample" = {
    "stream.properties" = {
      "resample.disable" = true;
    };
  };
}
```

**Declared in:** [nixos/modules/services/desktops/pipewire/pipewire.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/pipewire/pipewire.nix)

## `services.pipewire.extraConfig.jack`

Additional configuration for the PipeWire JACK server and client library.

Every item in this attrset becomes a separate drop-in file in `/etc/pipewire/jack.conf.d`.

See the [PipeWire wiki](https://gitlab.freedesktop.org/pipewire/pipewire/-/wikis/Config-JACK) for examples.

**Type:** `attribute set of (JSON value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "20-hide-midi" = {
    "jack.properties" = {
      "jack.show-midi" = false;
    };
  };
}
```

**Declared in:** [nixos/modules/services/desktops/pipewire/pipewire.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/pipewire/pipewire.nix)

## `services.pipewire.extraConfig.pipewire`

Additional configuration for the PipeWire server.

Every item in this attrset becomes a separate drop-in file in `/etc/pipewire/pipewire.conf.d`.

See `man pipewire.conf` for details, and [the PipeWire wiki](https://gitlab.freedesktop.org/pipewire/pipewire/-/wikis/Config-PipeWire) for examples.

See also:

- [PipeWire wiki - virtual devices](https://gitlab.freedesktop.org/pipewire/pipewire/-/wikis/Virtual-Devices) for creating virtual devices or remapping channels
- [PipeWire wiki - filter-chain](https://gitlab.freedesktop.org/pipewire/pipewire/-/wikis/Filter-Chain) for creating more complex processing pipelines
- [PipeWire wiki - network](https://gitlab.freedesktop.org/pipewire/pipewire/-/wikis/Network) for streaming audio over a network

**Type:** `attribute set of (JSON value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "10-clock-rate" = {
    "context.properties" = {
      "default.clock.rate" = 44100;
    };
  };
  "11-no-upmixing" = {
    "stream.properties" = {
      "channelmix.upmix" = false;
    };
  };
}
```

**Declared in:** [nixos/modules/services/desktops/pipewire/pipewire.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/pipewire/pipewire.nix)

## `services.pipewire.extraConfig.pipewire-pulse`

Additional configuration for the PipeWire PulseAudio server.

Every item in this attrset becomes a separate drop-in file in `/etc/pipewire/pipewire-pulse.conf.d`.

See `man pipewire-pulse.conf` for details, and [the PipeWire wiki](https://gitlab.freedesktop.org/pipewire/pipewire/-/wikis/Config-PulseAudio) for examples.

See also:

- [PipeWire wiki - PulseAudio tricks guide](https://gitlab.freedesktop.org/pipewire/pipewire/-/wikis/Guide-PulseAudio-Tricks) for more examples.

**Type:** `attribute set of (JSON value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "15-force-s16-info" = {
    "pulse.rules" = [
      {
        actions = {
          quirks = [
            "force-s16-info"
          ];
        };
        matches = [
          {
            "application.process.binary" = "my-broken-app";
          }
        ];
      }
    ];
  };
}
```

**Declared in:** [nixos/modules/services/desktops/pipewire/pipewire.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/pipewire/pipewire.nix)

## `services.pipewire.extraLadspaPackages`

List of packages that provide LADSPA plugins in `lib/ladspa` that should be made available to PipeWire for [filter chains](https://docs.pipewire.org/page_module_filter_chain.html).

Config packages have their required LADSPA plugins added automatically, so they don't need to be specified here. Config packages need to set `passthru.requiredLadspaPackages` for this to work.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ pkgs.noisetorch-ladspa ]
```

**Declared in:** [nixos/modules/services/desktops/pipewire/pipewire.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/pipewire/pipewire.nix)

## `services.pipewire.extraLv2Packages`

List of packages that provide LV2 plugins in `lib/lv2` that should be made available to PipeWire for [filter chains](https://docs.pipewire.org/page_module_filter_chain.html).

Config packages have their required LV2 plugins added automatically, so they don't need to be specified here. Config packages need to set `passthru.requiredLv2Packages` for this to work.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ pkgs.lsp-plugins ]
```

**Declared in:** [nixos/modules/services/desktops/pipewire/pipewire.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/pipewire/pipewire.nix)

## `services.pipewire.jack.enable`

Whether to enable JACK audio emulation.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/desktops/pipewire/pipewire.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/pipewire/pipewire.nix)

## `services.pipewire.pulse.enable`

Whether to enable PulseAudio server emulation.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/desktops/pipewire/pipewire.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/pipewire/pipewire.nix)

## `services.pipewire.raopOpenFirewall`

Opens UDP/6001-6002, required by RAOP/Airplay for timing and control data.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/desktops/pipewire/pipewire.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/pipewire/pipewire.nix)

## `services.pipewire.socketActivation`

Automatically run PipeWire when connections are made to the PipeWire socket.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/desktops/pipewire/pipewire.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/pipewire/pipewire.nix)

## `services.pipewire.systemWide`

If true, a system-wide PipeWire service and socket is enabled allowing all users in the "pipewire" group to use it simultaneously. If false, then user units are used instead, restricting access to only one user.

Enabling system-wide PipeWire is however not recommended and disabled by default according to https://github.com/PipeWire/pipewire/blob/0.3.11/NEWS#L14-L16

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/desktops/pipewire/pipewire.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/pipewire/pipewire.nix)

## `services.pipewire.wireplumber.enable`

Whether to enable WirePlumber, a modular session / policy manager for PipeWire

**Type:** `boolean`

**Default:**

```nix
config.services.pipewire.enable
```

**Declared in:** [nixos/modules/services/desktops/pipewire/wireplumber.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/pipewire/wireplumber.nix)

## `services.pipewire.wireplumber.package`

The WirePlumber derivation to use.

**Type:** `package`

**Default:**

```nix
pkgs.wireplumber
```

**Declared in:** [nixos/modules/services/desktops/pipewire/wireplumber.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/pipewire/wireplumber.nix)

## `services.pipewire.wireplumber.configPackages`

List of packages that provide WirePlumber configuration, in the form of `share/wireplumber/*/*.conf` files.

LV2/LADSPA dependencies will be picked up from config packages automatically via `passthru.requiredLv2Packages`/`passthru.requiredLadspaPackages`.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  (pkgs.writeTextDir "share/wireplumber/wireplumber.conf.d/10-bluez.conf" ''
    monitor.bluez.properties = {
      bluez5.roles = [ a2dp_sink a2dp_source bap_sink bap_source hsp_hs hsp_ag hfp_hf hfp_ag ]
      bluez5.codecs = [ sbc sbc_xq aac ]
      bluez5.enable-sbc-xq = true
      bluez5.hfphsp-backend = "native"
    }
  '')
]
```

**Declared in:** [nixos/modules/services/desktops/pipewire/wireplumber.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/pipewire/wireplumber.nix)

## `services.pipewire.wireplumber.extraConfig`

Additional configuration for the WirePlumber daemon when run in single-instance mode (the default in nixpkgs and currently the only supported way to run WirePlumber configured via `extraConfig`).

See also:

- [The configuration file](https://pipewire.pages.freedesktop.org/wireplumber/daemon/configuration/conf_file.html)
- [Modifying configuration](https://pipewire.pages.freedesktop.org/wireplumber/daemon/configuration/modifying_configuration.html)
- [Locations of files](https://pipewire.pages.freedesktop.org/wireplumber/daemon/configuration/locations.html)
- and the [configuration section](https://pipewire.pages.freedesktop.org/wireplumber/daemon/configuration.html) of the docs in general

Note that WirePlumber (and PipeWire) use dotted attribute names like `device.product.id`. These are not nested, but flat objects for WirePlumber/PipeWire, so to write these in nix expressions, remember to quote them like `"device.product.id"`. Have a look at the example for this.

**Type:** `attribute set of attribute set of (JSON value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "log-level-debug" = {
    "context.properties" = {
      # Output Debug log messages as opposed to only the default level (Notice)
      "log.level" = "D";
    };
  };
  "wh-1000xm3-ldac-hq" = {
    "monitor.bluez.rules" = [
      {
        matches = [
          {
            # Match any bluetooth device with ids equal to that of a WH-1000XM3
            "device.name" = "~bluez_card.*";
            "device.product.id" = "0x0cd3";
            "device.vendor.id" = "usb:054c";
          }
        ];
        actions = {
          update-props = {
            # Set quality to high quality instead of the default of auto
            "bluez5.a2dp.ldac.quality" = "hq";
          };
        };
      }
    ];
  };
}
```

**Declared in:** [nixos/modules/services/desktops/pipewire/wireplumber.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/pipewire/wireplumber.nix)

## `services.pipewire.wireplumber.extraLadspaPackages`

List of packages that provide LADSPA plugins in `lib/ladspa` that should be made available to WirePlumber for [filter chains](https://docs.pipewire.org/page_module_filter_chain.html).

Config packages have their required LADSPA plugins added automatically, so they don't need to be specified here. Config packages need to set `passthru.requiredLadspaPackages` for this to work.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ pkgs.noisetorch-ladspa ]
```

**Declared in:** [nixos/modules/services/desktops/pipewire/wireplumber.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/pipewire/wireplumber.nix)

## `services.pipewire.wireplumber.extraLv2Packages`

List of packages that provide LV2 plugins in `lib/lv2` that should be made available to WirePlumber for [filter chains](https://docs.pipewire.org/page_module_filter_chain.html).

Config packages have their required LV2 plugins added automatically, so they don't need to be specified here. Config packages need to set `passthru.requiredLv2Packages` for this to work.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ pkgs.lsp-plugins ]
```

**Declared in:** [nixos/modules/services/desktops/pipewire/wireplumber.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/pipewire/wireplumber.nix)

## `services.pipewire.wireplumber.extraScripts`

Additional scripts for WirePlumber to be used by configuration files.

Every item in this attrset becomes a separate lua file with the path relative to the `scripts` directory specified in the name of the item. The scripts get passed to the WirePlumber service via the `XDG_DATA_DIRS` variable. Scripts specified here are preferred over those shipped with WirePlumber if they occupy the same relative path.

For a script to be loaded, it needs to be specified as part of a component, and that component needs to be required by an active profile (e.g. `main`). Components can be defined in config files either via `extraConfig` or `configPackages`.

For the hello-world example, you'd have to add the following `extraConfig`:

```nix
  services.pipewire.wireplumber.extraConfig."99-hello-world" = {
    "wireplumber.components" = [
      {
        name = "test/hello-world.lua";
        type = "script/lua";
        provides = "custom.hello-world";
      }
    ];

    "wireplumber.profiles" = {
      main = {
        "custom.hello-world" = "required";
      };
    };
  };
```

See also:

- [Location of scripts](https://pipewire.pages.freedesktop.org/wireplumber/daemon/locations.html#location-of-scripts)
- [Components & Profiles](https://pipewire.pages.freedesktop.org/wireplumber/daemon/configuration/components_and_profiles.html)
- [Migration - Loading custom scripts](https://pipewire.pages.freedesktop.org/wireplumber/daemon/configuration/migration.html#loading-custom-scripts)

**Type:** `attribute set of strings concatenated with "\n"`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "test/hello-world.lua" = ''
    print("Hello, world!")
  '';
}
```

**Declared in:** [nixos/modules/services/desktops/pipewire/wireplumber.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/pipewire/wireplumber.nix)
