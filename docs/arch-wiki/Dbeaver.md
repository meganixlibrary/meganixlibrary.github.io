---
title: "Dbeaver"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Dbeaver"
license: "GFDL-1.3-or-later"
categories: ["Database management systems"]
revision: 845110
updated: "2025-08-23"
---

# Dbeaver

Dbeaver is a free multi-platform database administration tool. For more information about features, see the [official homepage](https://dbeaver.io/).

It supports popular databases such as [MySQL](MySQL.md), [MariaDB](MariaDB.md), [PostgreSQL](PostgreSQL.md), [SQLite](SQLite.md), Oracle database.

It provides a plugin architecture (based on Eclipse plugins architecture) that allows to modify much of the application behavior to provide database-specific functionality or features that are database-independent. This is a desktop application written in Java and based on Eclipse platform.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [dbeaver](https://archlinux.org/packages/?name=dbeaver) package. DBeaver relies on Java: for jvm installation and configuration, see [Java](Java.md).

## Troubleshooting

### JVM terminated error

If you are getting an error like this:

```
JVM terminated. Exit code=1
/bin/java
-XX:+IgnoreUnrecognizedVMOptions
-Xms64m
-Xmx1024m
-jar /usr/lib/dbeaver//plugins/org.eclipse.equinox.launcher_1.4.0.v20161219-1356.jar
-os linux
-ws gtk
-arch x86_64
-showsplash
-launcher /usr/lib/dbeaver/dbeaver
-name Dbeaver
--launcher.library /usr/lib/dbeaver//plugins/org.eclipse.equinox.launcher.gtk.linux.x86_64_1.1.551.v20171108-1834/eclipse_1630.so
-startup /usr/lib/dbeaver//plugins/org.eclipse.equinox.launcher_1.4.0.v20161219-1356.jar
--launcher.overrideVmargs
-exitdata 5b000e
-vm /bin/java
-vmargs
-XX:+IgnoreUnrecognizedVMOptions
-Xms64m
-Xmx1024m
-jar /usr/lib/dbeaver//plugins/org.eclipse.equinox.launcher_1.4.0.v20161219-1356.jar
```

Try adding `export _JAVA_OPTIONS="-Dswing.defaultlaf=com.sun.java.swing.plaf.gtk.GTKLookAndFeel"` to your [xinitrc](Xinit.md#xinitrc).

### DBeaver configuration location

The location of the DBeaver configuration files are located `~/.local/share/DBeaverData`

### Java version

DBeaver relies on Java 17 or above.

If you get an error message like this:

```
 Version <java version> of the JVM is not suitable for this product. Version: 17 or greater is required.
```

This means that your Java version is outdated. You can fix it by installing a newer Java version and [changing the default java](Java.md#switching-between-jvm).

### GUI elements too big or filled with black rectangles

For HiDPI screens, GUI elements of Dbeaver might appear too big and certain parts of the interface might be filled with black rectangles.

This can be fixed by setting the following [environment variables](Environment_variables.md):

```
GDK_SCALE=2
GDK_DPI_SCALE=0.5
```

or:

```
GDK_BACKEND=x11
```

Obviously the optimal values depend on the resolution of the screen, so a bit of trial and error might be needed. See [HiDPI](HiDPI.md) for more information.

### Broken clipboard on Plasma Wayland between DBeaver and other applications

Running DBeaver with Xwayland seems to fix the problem :

```
$ GDK_BACKEND=x11 dbeaver
```
