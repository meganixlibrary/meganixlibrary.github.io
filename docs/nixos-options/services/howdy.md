---
title: "services.howdy"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.howdy"
license: "MIT"
options: 4
---

# services.howdy

## `services.howdy.enable`

Whether to enable Howdy and its PAM module for face recognition. See `services.linux-enable-ir-emitter` for enabling the IR emitter support.

> **Caution:** Howdy is not a safe alternative to unlocking with your password. It can be fooled using a well-printed photo.
>
> Do **not** use it as the sole authentication method for your system.

> **Note:** By default, the `config.services.howdy.control` option is set to `"required"`, meaning it will act as a second-factor authentication in most services. To change this, set the option to `"sufficient"`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/howdy](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/howdy)

## `services.howdy.package`

The howdy package to use.

**Type:** `package`

**Default:**

```nix
pkgs.howdy
```

**Declared in:** [nixos/modules/services/security/howdy](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/howdy)

## `services.howdy.control`

PAM control flag to use for Howdy.

Sets the [`security.pam.howdy.control`](../security/pam.md#securitypamhowdycontrol) option.

Refer to `pam.conf(5)` for options.

**Type:** `string`

**Default:**

```nix
"required"
```

**Declared in:** [nixos/modules/services/security/howdy](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/howdy)

## `services.howdy.settings`

Howdy configuration file. Refer to <https://github.com/boltgolt/howdy/blob/d3ab99382f88f043d15f15c1450ab69433892a1c/howdy/src/config.ini> for options.

**Type:** `attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{
  core = {
    abort_if_lid_closed = true;
    abort_if_ssh = true;
    detection_notice = false;
    disabled = false;
    no_confirmation = false;
    suppress_unknown = false;
    timeout_notice = true;
    use_cnn = false;
    workaround = "off";
  };
  debug = {
    end_report = false;
    gtk_stdout = false;
    verbose_stamps = false;
  };
  rubberstamps = {
    enabled = false;
    stamp_rules = "nod		5s		failsafe     min_distance=12";
  };
  snapshots = {
    save_failed = false;
    save_successful = false;
  };
  video = {
    certainty = 3.5;
    dark_threshold = 60;
    device_format = "v4l2";
    device_fps = -1;
    device_path = "/dev/video2";
    exposure = -1;
    force_mjpeg = false;
    frame_height = -1;
    frame_width = -1;
    max_height = 320;
    recording_plugin = "opencv";
    rotate = 0;
    timeout = 4;
    warn_no_device = true;
  };
}
```

**Declared in:** [nixos/modules/services/security/howdy](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/howdy)
