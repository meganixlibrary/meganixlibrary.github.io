---
title: "SpeedyNote"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/SpeedyNote"
license: "GFDL-1.3-or-later"
categories: ["Note-taking software"]
revision: 876791
updated: "2026-05-27"
---

# SpeedyNote

**Related articles**

- [Xournal++](Xournal++.md)
- [Flatpak](Flatpak.md)

[SpeedyNote](https://github.com/alpha-liu-01/SpeedyNote) is a cross-platform note-taking application for stylus input, written in C++ with Qt 6. It supports pressure-sensitive inking, multi-layer editing, PDF annotation and an edgeless infinite canvas mode. The application is released under the GNU General Public License v3.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [speedynote](https://aur.archlinux.org/packages/speedynote/) (AUR) package.

Alternatively, SpeedyNote is available as a [Flatpak](Flatpak.md) from [Flathub](https://flathub.org/apps/org.speedynote.SpeedyNote):

```
$ flatpak install flathub org.speedynote.SpeedyNote
```

## File formats

SpeedyNote uses two native file formats:

- **`.snb`**: Bundle directory containing tiled page data. Used for both paged notebooks and edgeless canvas documents.
- **`.snbx`**: Compressed archive of an `.snb` bundle, intended for sharing and backup.

The legacy `.spn` format from the 0.x series is no longer supported.

## Command-line interface

The `speedynote` executable provides subcommands for batch operations on notebooks. Run `speedynote --help` for the full reference.

### Export to PDF

```
$ speedynote export-pdf input -o output
```

The `input` argument accepts either a single `.snb` bundle or a directory; in the latter case `output` must also be a directory. Common options include `--dpi` to set the export resolution, `--pages` to select a page range and `--annotations-only` to omit the PDF background.

### Export to SNBX

```
$ speedynote export-snbx input -o output
```

The `--no-pdf` option excludes the embedded source PDF, producing smaller archives.

### Import SNBX

```
$ speedynote import input -d destination
```

The `--add-to-library` option registers imported notebooks in the launcher timeline. Without it, the files are placed in `destination` but not surfaced in the UI.

All subcommands accept `--dry-run` to preview the operation, `--recursive` to descend into subdirectories, and `--json` for machine-readable output suitable for scripting.

## See also

- [Upstream repository](https://github.com/alpha-liu-01/SpeedyNote)
- [Flathub page](https://flathub.org/apps/org.speedynote.SpeedyNote)
