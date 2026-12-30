---
title: "PulseAudio/Examples: Use dynamic default sink with modules"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/PulseAudio/Examples#Use_dynamic_default_sink_with_modules"
license: "GFDL-1.3-or-later"
categories: ["Sound"]
revision: 858325
updated: "2025-12-21"
part_of: "PulseAudio/Examples.md"
---

# PulseAudio/Examples: Use dynamic default sink with modules

If you load a module that uses for example `master`, you can set a "dynamic" default sink with `master="@DEFAULT_SINK@"`.

This way the active chosen default sink will be used. If you change the default sink, the new default sink will be used on command reload/re-run or PulseAudio restart.
