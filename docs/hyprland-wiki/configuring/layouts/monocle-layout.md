---
title: "Monocle layout"
source: "hyprland-wiki"
url: "https://wiki.hypr.land/0.57.0/configuring/layouts/monocle-layout/"
license: "BSD-3-Clause"
---

# Monocle layout

Monocle is a layout where windows are always taking up the entire unreserved area of the workspace.

[demo_monocle.mp4](https://dl.hypr.land/wiki/demo_monocle.mp4)

## Quirks

Due to how layouts work, `hl.dsp.window.cycle_next()` will not work with Monocle.
For cycling monocle windows, either use `hl.dsp.layout("cyclenext")` or `hl.dsp.window.cycle_next({ tiled = true })`.

## Layout messages

Dispatcher `hl.dsp.layout()` arguments:

| name | description | params |
| --- | --- | --- |
| cyclenext | Cycle to the next window | none |
| cycleprev | Cycle to the previous window | none |
