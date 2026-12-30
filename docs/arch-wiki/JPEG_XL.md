---
title: "JPEG XL"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/JPEG_XL"
license: "GFDL-1.3-or-later"
categories: ["Image"]
revision: 888606
updated: "2026-10-24"
---

# JPEG XL

From [Wikipedia:JPEG XL](https://en.wikipedia.org/wiki/JPEG_XL):

JPEG XL is a royalty-free raster-graphics file format that supports both lossy and lossless compression. It is designed to outperform existing raster formats and thus become their universal replacement.

## Usage

[libjxl](https://archlinux.org/packages/?name=libjxl) comes with the official encoder/decoder programs: *cjxl* and *djxl*. JPEG XL is also supported by [imagemagick](https://archlinux.org/packages/?name=imagemagick) and [ffmpeg](https://archlinux.org/packages/?name=ffmpeg). To convert existing formats to jxl (JPEG files are compressed losslessly by default) use:

```
$ cjxl input.jpg lossless.jxl
```

When possible, cjxl/djxl are able to read/write the following image formats:

- OpenEXR (.exr)
- GIF (.gif)
- JPEG (.jpg/.jpeg)
- NetPBM (.pam/.pgm/.ppm)
- Portable FloatMap (.pfm)
- PGX Test Format (.pgx)
- Portable Network Graphics (.png)
- Animated PNG (.png/.apng)
- and JPEG XL itself (.jxl).

To display image metadata:

```
$ jxlinfo input.jxl
```

[Exiftool](List_of_applications/Multimedia/metadata.md) also supports jxl since 12.25, but might be limited by [some metadata](https://github.com/exiftool/exiftool/issues/157) that needs to be decoded. `--compress_boxes=0` flag can be passed to *cjxl* to keep metadata uncompressed, making it possible for Exiftool to parse it.

For file de-duplication purposes, it might be desirable to get the checksum of the actual encoded image:

```
$ exiftool -api ImageHashType=MD5 -ImageDataHash
```

## Support

Browsers:

- [Firefox](Firefox.md)
- [Chromium](Chromium.md)

Image viewers:

- [Gwenview](List_of_applications/Multimedia/image.md#graphical): install [kimageformats](https://archlinux.org/packages/?name=kimageformats)
- [nsxiv](https://archlinux.org/packages/?name=nsxiv)
- [swayimg](https://archlinux.org/packages/?name=swayimg)
- [imv](https://archlinux.org/packages/?name=imv)

Previewers:

- [Dolphin](Dolphin.md): install [kimageformats](https://archlinux.org/packages/?name=kimageformats)
- [ueberzugpp](https://archlinux.org/packages/?name=ueberzugpp)

## See also

- [Information and support status of JPEG XL](https://jpegxl.info/)
- [List of supported software](https://github.com/libjxl/libjxl/blob/main/doc/software_support.md)
- [Tracker for support status in software](https://github.com/avidseeker/awesome-areweyet/blob/main/jpegxl.md)
