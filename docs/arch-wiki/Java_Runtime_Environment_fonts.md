---
title: "Java Runtime Environment fonts"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Java_Runtime_Environment_fonts"
license: "GFDL-1.3-or-later"
aliases: ["Java Runtime Environment Fonts"]
categories: ["Fonts"]
revision: 850204
updated: "2025-10-22"
---

# Java Runtime Environment fonts

**Related articles**

- [Fonts](Fonts.md)
- [Font configuration](Font_configuration.md)
- [Microsoft fonts](Microsoft_fonts.md)
- [X Logical Font Description](X_Logical_Font_Description.md)

Some users may find the default [Java](Java.md) fonts or the display mode of fonts in Java applications to be unpleasant. Several methods to improve the font display in the Java Runtime Environment (JRE) are available. These methods may be used separately, but many users will find they achieve better results by combining them.

TrueType fonts appear to be the best supported format for use with Java.

## Anti-aliasing

[Anti-aliasing](https://en.wikipedia.org/wiki/Font_rasterization) of fonts is available with Oracle Java 1.6 and OpenJDK on Linux.

### Running an xsettings daemon

Java tries to get the system defaults through *xsettings*. On [GNOME](GNOME.md) you do not have to do anything, `gnome-settings-daemon` is already running. Otherwise [Xsettingsd](Xsettingsd.md) is a lightweight alternative.

### Overriding the automatically picked up settings

If you do not want to run an xsettings daemon, or the fonts still look ugly, there is also an [environment variable](Environment_variables.md) to configure anti-aliasing:

```
_JAVA_OPTIONS='-Dawt.useSystemAAFontSettings=setting'
```

Where `setting` is one of the values:

| Setting | Description |
|---|---|
| `off`, `false`, `default` | No anti-aliasing |
| `on` | Full anti-aliasing |
| `gasp` | Use the font's built-in hinting instructions |
| `lcd`, `lcd_hrgb` | Anti-aliasing tuned for many popular LCD monitors |
| `lcd_hbgr`, `lcd_vrgb`, `lcd_vbgr` | Alternative LCD monitor setting |

The `gasp` and `lcd` settings work well in many instances.

To optionally to use GTK look and feel, add the following instead:

```
_JAVA_OPTIONS='-Dswing.defaultlaf=com.sun.java.swing.plaf.gtk.GTKLookAndFeel'
```

> **Note:**
> - The described Java options only work for applications that draw their GUI in Java, like Jdownloader, and not for applications which utilize Java as backend only, like Openoffice.org and Matlab.
> - **TrueType** fonts contain a **g**rid-fitting **a**nd **s**can-conversion **p**rocedure (*GASP*) table with the designer's recommendations for the font's display at different point sizes. Some sizes are recommended to be fully anti-aliased, others are to be hinted, and some are to be displayed as bitmaps. Combinations are sometimes used for certain point sizes.

## Font selection

### TrueType fonts

Some Java applications may specify use of a particular TrueType font; these applications must be made aware of the directory path to the desired font. TrueType fonts are installed in the directory `/usr/share/fonts/TTF`. Add the following [environment variable](Environment_variables.md):

```
JAVA_FONTS=/usr/share/fonts/TTF
```

### Fixing tofu

Place font files in `/usr/lib/jvm/java-8-openjdk/jre/lib/fonts/fallback/`. Create it if needed.

Substitute the `/usr/lib/jvm/java-8-openjdk` for the `$JAVA_HOME` of the JRE you are actually using. Note that the feature is removed since Oracle Java 9, as Oracle [considers it a bug](https://bugs.java.com/bugdatabase/view_bug?bug_id=8039273) to encourage users to change `lib`, moved the configuration files to `conf` and called the fallback functionality a "mis-feature". The specific function providing this behavior is `sun.awt.FontConfiguration.getInstalledFallbackFonts`, and OpenJDK seems to still have it.

Doing so makes Java always add the fonts in this directory into the fallback sequence to look for character shapes (glyphs) in. This way, no matter what fonts the application has asked for, these additional fonts will provide the missing glyphs when needed.

## See also

- [Java Font Configuration Files](https://docs.oracle.com/en/java/javase/11/intl/font-configuration-files.html) (Java 11); [Java 8](https://docs.oracle.com/javase/8/docs/technotes/guides/intl/fontconfig.html)
