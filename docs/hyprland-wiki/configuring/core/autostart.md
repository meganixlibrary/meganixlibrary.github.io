---
title: "Autostart"
source: "hyprland-wiki"
url: "https://wiki.hypr.land/0.57.0/configuring/core/autostart/"
license: "BSD-3-Clause"
---

# Autostart

Autostarting apps can be done using the `hyprland.start` event:

```lua
hl.on("hyprland.start", function()
    hl.exec_cmd(terminal)
    hl.exec_cmd("nm-applet")
    hl.exec_cmd("waybar & hyprpaper & firefox") -- Execute waybar, hyprpaper, firefox
end)
```

In the same vein, you can spawn processes on exit by listening to `hyprland.shutdown`.
See more about `hl.on` over at [Events](advanced-configuration/events.md).
