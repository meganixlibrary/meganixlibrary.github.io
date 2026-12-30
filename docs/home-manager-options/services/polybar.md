---
title: "services.polybar"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/polybar.html"
license: "MIT"
options: 6
---

# services.polybar

## `services.polybar.enable`

Whether to enable Polybar status bar.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/polybar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/polybar.nix)

## `services.polybar.package`

The polybar package to use.

**Type:** `package`

**Default:**

```nix
pkgs.polybar
```

**Example:**

```nix
pkgs.polybar.override {
  i3GapsSupport = true;
  alsaSupport = true;
  iwSupport = true;
  githubSupport = true;
}
```

**Declared in:** [home-manager/modules/services/polybar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/polybar.nix)

## `services.polybar.config`

Polybar configuration. Can be either path to a file, or set of attributes that will be used to create the final configuration. See also [`services.polybar.settings`](#servicespolybarsettings) for a more nix-friendly format.

**Type:** `(attribute set of attribute set of (string or boolean or signed integer or list of string)) or absolute path convertible to it`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "bar/top" = {
    monitor = "\${env:MONITOR:eDP1}";
    width = "100%";
    height = "3%";
    radius = 0;
    modules-center = "date";
  };

  "module/date" = {
    type = "internal/date";
    internal = 5;
    date = "%d.%m.%y";
    time = "%H:%M";
    label = "%time%  %date%";
  };
}
```

**Declared in:** [home-manager/modules/services/polybar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/polybar.nix)

## `services.polybar.extraConfig`

Additional configuration to add.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  [module/date]
  type = internal/date
  interval = 5
  date = "%d.%m.%y"
  time = %H:%M
  format-prefix-foreground = \''${colors.foreground-alt}
  label = %time%  %date%
''
```

**Declared in:** [home-manager/modules/services/polybar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/polybar.nix)

## `services.polybar.script`

This script will be used to start the polybars. Set all necessary environment variables here and start all bars. It can be assumed that `polybar` executable is in the `PATH`.

Note, this script must start all bars in the background and then terminate.

**Type:** `strings concatenated with "\n"`

**Example:**

```nix
"polybar bar &"
```

**Declared in:** [home-manager/modules/services/polybar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/polybar.nix)

## `services.polybar.settings`

Polybar configuration. This takes a nix attrset and converts it to the strange data format that polybar uses. Each entry will be converted to a section in the output file. Several things are treated specially: nested keys are converted to dash-separated keys; the special `text` key is ignored as a nested key, to allow mixing different levels of nesting; and lists are converted to polybar's `foo-0, foo-1, ...` format.

For example:

```nix
"module/volume" = {
  type = "internal/pulseaudio";
  format.volume = "<ramp-volume> <label-volume>";
  label.muted.text = "🔇";
  label.muted.foreground = "#666";
  ramp.volume = ["🔈" "🔉" "🔊"];
  click.right = "pavucontrol &";
}
```

becomes:

```ini
[module/volume]
type=internal/pulseaudio
format-volume=<ramp-volume> <label-volume>
label-muted=🔇
label-muted-foreground=#666
ramp-volume-0=🔈
ramp-volume-1=🔉
ramp-volume-2=🔊
click-right=pavucontrol &
```

**Type:** `attribute set of attribute sets`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "module/volume" = {
    type = "internal/pulseaudio";
    format.volume = "<ramp-volume> <label-volume>";
    label.muted.text = "🔇";
    label.muted.foreground = "#666";
    ramp.volume = ["🔈" "🔉" "🔊"];
    click.right = "pavucontrol &";
  };
}
```

**Declared in:** [home-manager/modules/services/polybar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/polybar.nix)
