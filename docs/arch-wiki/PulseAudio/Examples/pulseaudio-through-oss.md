---
title: "PulseAudio/Examples: PulseAudio through OSS"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/PulseAudio/Examples#PulseAudio_through_OSS"
license: "GFDL-1.3-or-later"
categories: ["Sound"]
revision: 858325
updated: "2025-12-21"
part_of: "PulseAudio/Examples.md"
---

# PulseAudio/Examples: PulseAudio through OSS

Add the following to `/etc/pulse/default.pa`:

```
load-module module-oss
```

Then start PulseAudio as usual, making sure that sinks and sources are defined for OSS devices.
