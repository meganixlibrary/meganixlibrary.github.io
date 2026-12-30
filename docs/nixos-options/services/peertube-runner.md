---
title: "services.peertube-runner"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.peertube-runner"
license: "MIT"
options: 11
---

# services.peertube-runner

## `services.peertube-runner.enable`

Whether to enable peertube-runner.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/peertube-runner.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/peertube-runner.nix)

## `services.peertube-runner.enabledJobTypes`

Job types that this runner will execute.

**Type:** `non-empty (list of string)`

**Default:**

```nix
[
  "vod-web-video-transcoding"
  "vod-hls-transcoding"
  "vod-audio-merge-transcoding"
  "live-rtmp-hls-transcoding"
  "video-studio-transcoding"
  "video-transcription"
]
```

**Example:**

```nix
[
  "video-transcription"
]
```

**Declared in:** [nixos/modules/services/web-apps/peertube-runner.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/peertube-runner.nix)

## `services.peertube-runner.package`

The runner package to use.

**Type:** `package`

**Default:**

```nix
pkgs.peertube.runner
```

**Declared in:** [nixos/modules/services/web-apps/peertube-runner.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/peertube-runner.nix)

## `services.peertube-runner.group`

Group under which peertube-runner runs.

**Type:** `string`

**Default:**

```nix
"prunner"
```

**Example:**

```nix
"peertube-runner"
```

**Declared in:** [nixos/modules/services/web-apps/peertube-runner.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/peertube-runner.nix)

## `services.peertube-runner.instancesToRegister`

PeerTube instances to register this runner with.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  personal = {
    registrationTokenFile = "/run/secrets/my-peertube-instance-registration-token";
    runnerDescription = "Runner for video transcription";
    runnerName = "Transcription";
    url = "https://mypeertubeinstance.com";
  };
}
```

**Declared in:** [nixos/modules/services/web-apps/peertube-runner.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/peertube-runner.nix)

## `services.peertube-runner.instancesToRegister.<name>.registrationTokenFile`

Path to a file containing a registration token for the PeerTube instance.

See how to generate registration tokens at <https://docs.joinpeertube.org/admin/remote-runners#manage-remote-runners>.

**Type:** `absolute path`

**Example:**

```nix
"/run/secrets/my-peertube-instance-registration-token"
```

**Declared in:** [nixos/modules/services/web-apps/peertube-runner.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/peertube-runner.nix)

## `services.peertube-runner.instancesToRegister.<name>.runnerDescription`

Runner description declared to the PeerTube instance.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"Runner for video transcription"
```

**Declared in:** [nixos/modules/services/web-apps/peertube-runner.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/peertube-runner.nix)

## `services.peertube-runner.instancesToRegister.<name>.runnerName`

Runner name declared to the PeerTube instance.

**Type:** `string`

**Example:**

```nix
"Transcription"
```

**Declared in:** [nixos/modules/services/web-apps/peertube-runner.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/peertube-runner.nix)

## `services.peertube-runner.instancesToRegister.<name>.url`

URL of the PeerTube instance.

**Type:** `string`

**Example:**

```nix
"https://mypeertubeinstance.com"
```

**Declared in:** [nixos/modules/services/web-apps/peertube-runner.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/peertube-runner.nix)

## `services.peertube-runner.settings`

Configuration for peertube-runner.

See available configuration options at <https://docs.joinpeertube.org/maintain/tools#configuration>.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  jobs.concurrency = 4;
  ffmpeg = {
    threads = 0; # Let ffmpeg automatically choose.
    nice = 5;
  };
  transcription.model = "large-v3";
}
```

**Declared in:** [nixos/modules/services/web-apps/peertube-runner.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/peertube-runner.nix)

## `services.peertube-runner.user`

User account under which peertube-runner runs.

**Type:** `string`

**Default:**

```nix
"prunner"
```

**Example:**

```nix
"peertube-runner"
```

**Declared in:** [nixos/modules/services/web-apps/peertube-runner.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/peertube-runner.nix)
