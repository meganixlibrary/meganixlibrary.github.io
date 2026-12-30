---
title: "Comparison of tiling compositors"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Comparison_of_tiling_compositors"
license: "GFDL-1.3-or-later"
categories: ["Software comparisons"]
revision: 877071
updated: "2026-05-28"
---

# Comparison of tiling compositors

This article provides an unbiased comparison of the most popular *tiling* Wayland compositors (as opposed to *floating* window managers).

## Comparison table

> **This article or section needs expansion.** **Reason:** This table is incomplete and possibly contains incorrect information. (Discuss in [Talk:Comparison of tiling compositors](https://wiki.archlinux.org/title/Talk:Comparison_of_tiling_compositors))

| Window Manager | Written in | Configured with | Management style | System tray support | On-the-fly reload | Information bars | Default layouts | Pixel usage | External control | Library | Multiple (n) monitor behavior | Maintenance |  |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **[Cagebreak](Cagebreak.md)** | C | Text | Manual |  |  |  |  |  |  | libx, wlroots |  | Active |  |
| **[cwc](Cwc.md)** | C | C, Lua | Dynamic |  |  |  |  |  |  | wlroots |  | Active |  |
| **[dwl](Dwl.md)** | C | C (recompile) | Dynamic | Optional patch | Optional patch | Optional patch | master, monocle | 1px border | Optional patch | wlroots | n regions, 9 workspaces fixed to each region | Active |  |
| **[Hyprland](Hyprland.md)** | C++ | Lua | Dynamic, Scrolling | None | Yes (automatic) | None | dwindle (default), master, scrolling | Configurable titles and borders | hyprctl | Aquamarine | Configurable | Active |  |
| **[MangoWM](MangoWM.md)** | C | Text | Dynamic, Scrolling | None | Yes | None | [\[1\]](https://mangowm.github.io/docs/window-management/layouts#supported-layouts) | Variable borders, no titles | mmsg | wlroots | n regions, 9 workspaces fixed to each region | Active |  |
| **miracle-wm** | C++ | YAML | Manual | None | Yes |  |  | Configurable titles and borders | swaymsg | Mir | Configurable | Active, in early development |  |
| **[niri](Niri.md)** | Rust | [KDL](https://kdl.dev) | Scrolling | None | Yes | None |  |  | niri msg | Smithay | Per-monitor dynamic workspaces | Active |  |
| **[Qtile](Qtile.md)** | Python | Python | Dynamic | Built-in, via freedesktop StatusNotifierItem | Built-in preview(?) | Built-in | [Several built-in options](https://docs.qtile.org/en/stable/manual/ref/layouts.html#) |  |  | wlroots |  | Active |  |
| **[river-classic](River-classic.md)** | [Zig](Zig.md) | Bash (default), any language | Dynamic | Yes | Yes |  |  |  | riverctl | wlroots |  | Active, in early development |  |
| **[Sway](Sway.md)** | C | Text | Dynamic(?) | Yes | Yes | Built-in (swaybar) |  |  | swaymsg | wlroots |  | Active |  |
| **Velox** | C | Text | Dynamic |  |  | Built-in |  |  |  | swc |  | Inactive |  |
