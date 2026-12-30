---
title: "PulseAudio/Examples: Pipe a source directly into a sink"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/PulseAudio/Examples#Pipe_a_source_directly_into_a_sink"
license: "GFDL-1.3-or-later"
categories: ["Sound"]
revision: 858325
updated: "2025-12-21"
part_of: "PulseAudio/Examples.md"
---

# PulseAudio/Examples: Pipe a source directly into a sink

Sometimes you want an input to be replicated to an output, e.g. if you want to play back your microphone on your speakers for troubleshooting, or want to hear your capture card's captured audio. Here is how to set that up dynamically using [module-loopback](https://www.freedesktop.org/wiki/Software/PulseAudio/Documentation/User/Modules/#module-loopback):

```
$ pactl load-module module-loopback source=input_name sink=sink_name
```

This command will print the module's ID so that you can stop the piping later like this:

```
$ pactl unload-module id
```

If you lose the ID, you can obtain it from `pactl list modules short`.
