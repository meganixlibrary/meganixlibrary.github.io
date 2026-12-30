---
title: "cmus"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Cmus"
license: "GFDL-1.3-or-later"
categories: ["Music", "Console applications"]
revision: 857701
updated: "2025-12-20"
---

# cmus

[cmus](https://cmus.github.io/) *(C\* MUsic Player)* is a small, fast and powerful console audio player which supports most major audio formats. Various features include gapless playback, ReplayGain support, MP3 and Ogg streaming, live filtering, instant startup, customizable key-bindings, and vi-style default key-bindings.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [cmus](https://archlinux.org/packages/?name=cmus) package.

See the optional dependencies for available [codecs](Codecs_and_containers.md) and output plugins (installed can be listed with `cmus --plugins`).

### Using cmus with ALSA

[Install](Help/Reading.md#installation-of-packages) the [alsa-lib](https://archlinux.org/packages/?name=alsa-lib) package.

When using cmus with [ALSA](Advanced_Linux_Sound_Architecture.md) the default configuration does not allow playing music. What you might encounter when trying to start cmus is a blank terminal line with no output whatsoever. To fix it, create a new configuration file and set the following variables:

`~/.config/cmus/rc`
```
set output_plugin=alsa
set dsp.alsa.device=default
set mixer.alsa.device=default
set mixer.alsa.channel=Master
```

## Usage

See [cmus(1)](https://man.archlinux.org/man/cmus.1), [cmus-tutorial(7)](https://man.archlinux.org/man/cmus-tutorial.7) and [cmus-remote(1)](https://man.archlinux.org/man/cmus-remote.1).

## Configuration

To configure cmus, see [cmus(1)](https://man.archlinux.org/man/cmus.1).

### Remote control

Cmus can be controlled externally through a unix-socket with `cmus-remote`. This makes it easy to control playback through an external application or key-binding.

One such usage of this feature is to control playback in Cmus with the XF86 keyboard events. The following script when run will start Cmus in an xterm terminal if it is not running, otherwise it will will toggle play/pause:

```
#!/bin/sh

if ! pgrep -x cmus ; then
  xterm -e cmus
else
  cmus-remote -u
fi
```

Copy the code above into a file `~/bin/cplay` and make it [executable](Help/Reading.md#make-executable).

To use cmus-remote in [Openbox](Openbox.md), see [Openbox#rc.xml](Openbox.md#rcxml).

### JACK

To make cmus work with JACK server run the above command in cmus:

```
:set output_plugin=jack
```

## Audio scrobbling

Cmus does not support audio scrobbling itself, but there is [third party solutions](https://github.com/cmus/cmus/wiki/status-display-programs#audio-scrobbling-to-eg-lastfm-or-librefm). Install [cmusfm](https://aur.archlinux.org/packages/cmusfm/) (AUR) for Last.fm or Libre.fm scrobbling. For initial configuration run `cmusfm init` and follow link to perform authentication.

By default cmusfm scrobbles to the Last.fm service. However, it is possible to change this behavior by modifying **service-api-url** and **service-auth-url** options in the configuration file (`~/.config/cmus/cmusfm.conf`). Afterwards, one should reinitialize cmusfm `cmusfm init` in order to authenticate with new scrobbling service. In order to use Libre.fm as a scrobbling service, one shall use configuration as follows:

`~/.config/cmus/cmusfm.conf`
```
service-api-url = "https://libre.fm/2.0/"
service-auth-url = "https://libre.fm/api/auth"
```

Next step is to set cmusfm as *status program* for cmus. Execute command in main cmus window `:set status_display_program=cmusfm`

## Troubleshooting

### Cannot see tracks after adding

If you cannot see tracks just added, that can be because you did not install [ffmpeg](https://archlinux.org/packages/?name=ffmpeg) package. You can see available files extension with:

```
$ cmus --plugins
```

## See also

- [Git Repository](https://github.com/cmus/cmus)
- [Website](https://cmus.github.io/)
- [User submitted scripts](https://github.com/cmus/cmus/wiki)
