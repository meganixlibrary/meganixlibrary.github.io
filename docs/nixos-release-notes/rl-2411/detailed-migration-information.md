---
title: "Release 24.11 (“Vicuña”, 2024.11/28): Detailed Migration Information"
source: "nixos-release-notes"
url: "https://nixos.org/manual/nixos/stable/release-notes.html#sec-release-24.11-migration"
license: "MIT"
part_of: "rl-2411.md"
---

# Release 24.11 (“Vicuña”, 2024.11/28): Detailed Migration Information

## `sound` options removal

The `sound` options have been largely removed, as they are unnecessary for most modern setups, and cause issues when enabled.

If you set `sound.enable` in your configuration:

- If you are using Pulseaudio or PipeWire, simply remove that option
- If you are not using an external sound server, and want volumes to be persisted across shutdowns, set `hardware.alsa.enablePersistence = true` instead

If you set `sound.enableOSSEmulation` in your configuration:

- Make sure it is still necessary, as very few applications actually use OSS
- If necessary, set `boot.kernelModules = [ "snd_pcm_oss" ]`

If you set `sound.extraConfig` in your configuration:

- If you are using another sound server, like Pulseaudio, JACK or PipeWire, migrate your configuration to that
- If you are not using an external sound server, set `environment.etc."asound.conf".text = yourExtraConfig` instead

If you set `sound.mediaKeys` in your configuration:

- Preferably switch to handling media keys in your desktop environment/compositor
- If you want to maintain the exact behavior of the option, use the following snippet

```nix
{
  services.actkbd =
    let
      volumeStep = "1%";
    in
    {
      enable = true;
      bindings = [
        # "Mute" media key
        {
          keys = [ 113 ];
          events = [ "key" ];
          command = "${alsa-utils}/bin/amixer -q set Master toggle";
        }

        # "Lower Volume" media key
        {
          keys = [ 114 ];
          events = [
            "key"
            "rep"
          ];
          command = "${alsa-utils}/bin/amixer -q set Master ${volumeStep}- unmute";
        }

        # "Raise Volume" media key
        {
          keys = [ 115 ];
          events = [
            "key"
            "rep"
          ];
          command = "${alsa-utils}/bin/amixer -q set Master ${volumeStep}+ unmute";
        }

        # "Mic Mute" media key
        {
          keys = [ 190 ];
          events = [ "key" ];
          command = "${alsa-utils}/bin/amixer -q set Capture toggle";
        }
      ];
    };
}
```

## `hardware.deviceTree.overlays` compatible string matching

The original compatible string implementation in older NixOS versions relied on substring matching, which is incorrect for overlays with multiple compatible strings and other cases.

The new behavior is consistent with what other tools already do - the overlay is considered applicable if, and only if, *any* of the compatible strings in the overlay match *any* of the compatible strings in the DT.

To provide some examples:

| Overlay `compatible` | DT `compatible` | Pre-24.11 behavior | Correct behavior | Notes |
|----|----|----|----|----|
| `"foo"` | `"foo", "bar"` | match | match | Most common use case does not change |
| `"foo"` | `"foobar"` | match | no match | Substrings should not be matched |
| `"foo bar"` | `"foo", "bar"` | match | no match | Separators should not be matched to spaces |
| `"foo", "bar"` | `"baz", "bar"` | no match | match | One compatible string matching is enough |

Note that this also allows writing overlays that explicitly apply to multiple boards.
