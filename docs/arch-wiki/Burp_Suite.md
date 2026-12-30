---
title: "Burp Suite"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Burp_Suite"
license: "GFDL-1.3-or-later"
categories: ["Proxy servers", "Security testing"]
revision: 888571
updated: "2026-10-23"
---

# Burp Suite

From the [official website](https://portswigger.net/burp/):

Burp Suite is an integrated platform for performing security testing of web applications. Its various tools work seamlessly together to support the entire testing process, from initial mapping and analysis of an application's attack surface, to finding and exploiting security vulnerabilities.

## Installation

[Install](Help/Reading.md#installation-of-packages) [burpsuite](https://aur.archlinux.org/packages/burpsuite/) (AUR) or [burpsuite-pro](https://aur.archlinux.org/packages/burpsuite-pro/) (AUR).

This will install Burp Suite Community (free edition) or the commercial edition (license needed).

## Configuration

Burp Proxy will work out of the box with HTTP connections. For HTTPS, PortSwigger's certificate must be installed first.

### Install HTTPS certificate in Firefox

Start up Burp:

```
$ burpsuite
```

Open the *Proxy > Options*. In the *Proxy Listeners* section add a new interface. Set *Interface* to `127.0.0.1:8080` and make sure the *Running* checkbox is enabled.

Navigate to <http://127.0.0.1:8080/> in Firefox, click the *CA Certificate* link at top right and save the certificate file somewhere.

In Firefox open the *Options* tab and go to *Privacy & Security > Certificates > View Certificates... > Authorities*. Click *Import* and select the file. Check the *Trust this CA to identify websites* checkbox and click *OK*.

## Troubleshooting

### Fix segfault during startup

The [harfbuzz](https://archlinux.org/packages/?name=harfbuzz) package update to 4.0.0 causes Burp to segfault during startup when used with the JRE that ships with Burp.

Use Java 18 instead of the 16 JRE that ships with Burp:

```
$ app_java_home=/usr/lib/jvm/java-18-openjdk ~/BurpSuitePro/BurpSuitePro
```

For the desktop entry change the Exec line to:

`~/.local/share/applications/install4j_<install_id>-BurpSuitePro.desktop`
```
Exec=env app_java_home=/usr/lib/jvm/java-18-openjdk /home/user/BurpSuitePro/BurpSuitePro %U
```

### Fix small fonts on screens with HiDPI

Screens with high resolutions will show Burp's GUI with very small fonts when opened. To solve this, run the burp suite from the command line providing VMOptions to scale it up.

```
$ java -Dsun.java2d.dpiaware=true -Dsun.java2d.uiScale=2.0 -jar /usr/share/burpsuite/burpsuite.jar
```

### Wayland support

Java has experimental support for Wayland through project [Wakefield](https://openjdk.org/projects/wakefield/). This is beneficial when using HiDPI monitor with scaling.

[Install](Help/Reading.md#installation-of-packages) [jdk-openjdk-wakefield](https://aur.archlinux.org/packages/jdk-openjdk-wakefield/) (AUR) or [jre-openjdk-wakefield](https://aur.archlinux.org/packages/jre-openjdk-wakefield/) (AUR), set `java-25-openjdk-wakefield` as the [default Java environment](Java.md#change-default-java-environment) then launch Burp Suite Pro using the following command, or include the Java options in the script that executes the JAR (by default `/usr/bin/burpsuite-pro`):

```
$ _JAVA_OPTIONS="-Dawt.toolkit.name=WLToolkit -Dsun.java2d.vulkan=True" burpsuite-pro
```

Alternatively, install [Xwayland](Wayland.md#xwayland) and restart your compositor. HiDPI monitors with scaling enabled will lead to blurriness.

### Scrambled text or invisible text

If experiencing scrambled text or invisible text, especially on the Comparer when running Burp Suite on Wayland via XWayland, then disable [Xrender](https://docs.oracle.com/en/java/javase/25/troubleshoot/java-2d-properties.html#JSTGD-GUID-594ED735-F236-404D-8BDF-CCB4AFF1C1C1).

`~/BurpSuite/user.vmoptions`
```
-Dsun.java2d.xrender=false
```

Before modifying the settings, you can test disabling this option fixes the issue.

```
~/BurpSuite/jre/bin/java -jar ~/BurpSuite/burpsuite.jar -Dsun.java2d.xrender=false
```

## See also

- [Burp Suite video tutorials](https://portswigger.net/burp/tutorials/)
