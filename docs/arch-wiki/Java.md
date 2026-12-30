---
title: "Java"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Java"
license: "GFDL-1.3-or-later"
aliases: ["JDK"]
categories: ["Programming languages", "Oracle"]
revision: 886056
updated: "2026-09-23"
---

# Java

**Related articles**

- [Java Package Guidelines](https://wiki.archlinux.org/title/Java_Package_Guidelines)
- [Java Runtime Environment fonts](Java_Runtime_Environment_fonts.md)
- [List of programming languages](List_of_programming_languages.md)

From the [Wikipedia article](https://en.wikipedia.org/wiki/Java_%28programming_language%29):

Java is a programming language originally developed by Sun Microsystems and released in 1995 as a core component of Sun Microsystems' Java platform. The language derives much of its syntax from C and C++ but has a simpler object model and fewer low-level facilities. Java applications are typically compiled to bytecode that can run on any Java virtual machine ([JVM](https://en.wikipedia.org/wiki/Java_virtual_machine)) regardless of computer architecture.

[Arch Linux](https://wiki.archlinux.org/title/Arch_Linux) officially supports the open source [OpenJDK](https://openjdk.java.net/) [versions](https://en.wikipedia.org/wiki/Java_version_history#Release_table) 8, 11, 17, 21, and 25 — *Long-Term Support* (LTS) versions, and 27 — the latest released version. All these JVMs can be installed without conflict and switched between using helper script *archlinux-java* ([installed](Help/Reading.md#installation-of-packages) with [java-runtime-common](https://archlinux.org/packages/?name=java-runtime-common) package). Several other Java environments are available in [Arch User Repository](https://wiki.archlinux.org/title/Arch_User_Repository) but are not officially supported.

## Installation

> **Note:**
> - Arch Linux officially supports the [OpenJDK](Java.md#openjdk) implementations only.
> - After installation, the Java environment will need to be recognized by the [shell](Command-line_shell.md) (`$PATH` variable). This can be done by sourcing `/etc/profile` from the command line, by logging out/in again of the [Desktop environment](Desktop_environment.md), or by rebooting.

Two *common* packages are respectively pulled as dependency, named [java-runtime-common](https://archlinux.org/packages/?name=java-runtime-common) (containing common files for *Java Runtime Environment*s) and [java-environment-common](https://archlinux.org/packages/?name=java-environment-common) (containing common files for *Java Development Kit*s).

The provided `/etc/profile.d/jre.sh` and `/etc/profile.d/jre.csh` files point to a linked location `/usr/lib/jvm/default/bin`, set by the *archlinux-java* helper script.

> **Tip:** The `/usr/lib/jvm/default` and `/usr/lib/jvm/default-runtime` symbolic links should **always** be edited with `archlinux-java`, which is used to display and point to a working default Java runtime environment.

Most executables of the Java installation are provided by direct links in `/usr/bin/`, while others are available in `$PATH`.

Arch does not use `JAVA_HOME`. If a program explicitly requires `JAVA_HOME`, set `JAVA_HOME=/usr/lib/jvm/default`.

### OpenJDK

[OpenJDK](https://en.wikipedia.org/wiki/OpenJDK) is an open-source implementation of the *Java Platform, Standard Edition* (Java SE), designated as the official reference implementation. There are several distributors of OpenJDK builds such as [Adoptium](https://adoptium.net) (formerly known as AdoptOpenJDK) and [Amazon Corretto](https://aws.amazon.com/corretto/). The Arch Linux OpenJDK packages are built from the [upstream OpenJDK source code](https://hg.openjdk.java.net/).

- **Headless JRE**: The minimal Java runtime environment—is needed for executing non-GUI Java programs.
- **Full JRE**: Full Java runtime environment—is needed for executing GUI Java programs.
- **JDK**: [Java Development Kit](https://en.wikipedia.org/wiki/Java_Development_Kit)—is needed for Java development.

JDK, full JRE and headless JRE conflict with each other, as the smaller packages are subsets:

- JDK conflicts and provides full JRE,
- full JRE conflicts and provides headless JRE.

| Version | Headless JRE | Full JRE | JDK | Documentation | Sources |
|---|---|---|---|---|---|
| [OpenJDK 27](https://openjdk.java.net/projects/jdk/27/) | [jre-openjdk-headless](https://archlinux.org/packages/?name=jre-openjdk-headless) | [jre-openjdk](https://archlinux.org/packages/?name=jre-openjdk) | [jdk-openjdk](https://archlinux.org/packages/?name=jdk-openjdk) | [openjdk-doc](https://archlinux.org/packages/?name=openjdk-doc) | [openjdk-src](https://archlinux.org/packages/?name=openjdk-src) |
| [OpenJDK 25](https://openjdk.java.net/projects/jdk/25/) | [jre25-openjdk-headless](https://archlinux.org/packages/?name=jre25-openjdk-headless) | [jre25-openjdk](https://archlinux.org/packages/?name=jre25-openjdk) | [jdk25-openjdk](https://archlinux.org/packages/?name=jdk25-openjdk) | [openjdk25-doc](https://archlinux.org/packages/?name=openjdk25-doc) | [openjdk25-src](https://archlinux.org/packages/?name=openjdk25-src) |
| [OpenJDK 21](https://openjdk.java.net/projects/jdk/21/) | [jre21-openjdk-headless](https://archlinux.org/packages/?name=jre21-openjdk-headless) | [jre21-openjdk](https://archlinux.org/packages/?name=jre21-openjdk) | [jdk21-openjdk](https://archlinux.org/packages/?name=jdk21-openjdk) | [openjdk21-doc](https://archlinux.org/packages/?name=openjdk21-doc) | [openjdk21-src](https://archlinux.org/packages/?name=openjdk21-src) |
| [OpenJDK 17](https://openjdk.java.net/projects/jdk/17/) | [jre17-openjdk-headless](https://archlinux.org/packages/?name=jre17-openjdk-headless) | [jre17-openjdk](https://archlinux.org/packages/?name=jre17-openjdk) | [jdk17-openjdk](https://archlinux.org/packages/?name=jdk17-openjdk) | [openjdk17-doc](https://archlinux.org/packages/?name=openjdk17-doc) | [openjdk17-src](https://archlinux.org/packages/?name=openjdk17-src) |
| [OpenJDK 11](https://openjdk.java.net/projects/jdk/11/) | [jre11-openjdk-headless](https://archlinux.org/packages/?name=jre11-openjdk-headless) | [jre11-openjdk](https://archlinux.org/packages/?name=jre11-openjdk) | [jdk11-openjdk](https://archlinux.org/packages/?name=jdk11-openjdk) | [openjdk11-doc](https://archlinux.org/packages/?name=openjdk11-doc) | [openjdk11-src](https://archlinux.org/packages/?name=openjdk11-src) |
| [OpenJDK 8](https://openjdk.java.net/projects/jdk8/) | [jre8-openjdk-headless](https://archlinux.org/packages/?name=jre8-openjdk-headless) | [jre8-openjdk](https://archlinux.org/packages/?name=jre8-openjdk) | [jdk8-openjdk](https://archlinux.org/packages/?name=jdk8-openjdk) | [openjdk8-doc](https://archlinux.org/packages/?name=openjdk8-doc) | [openjdk8-src](https://archlinux.org/packages/?name=openjdk8-src) |

**IcedTea-Web** — Java Web Start and the deprecated Java browser plugin.

<https://icedtea.classpath.org/download/icedtea-web-docs/1.8/html/en/icedtea-web.html> || [icedtea-web](https://archlinux.org/packages/?name=icedtea-web)

**OpenJDK EA** — OpenJDK Early-Access build for development version from Oracle.

<https://jdk.java.net> || [java-openjdk-ea-bin](https://aur.archlinux.org/packages/java-openjdk-ea-bin/) (AUR)

**OpenJDK GA** — OpenJDK General-Availability Release build from Oracle.

<https://jdk.java.net> || [java-openjdk-bin](https://aur.archlinux.org/packages/java-openjdk-bin/) (AUR)

**OpenJDK Wakefield** — Support implementation in JDK for the Wayland display server.

<https://openjdk.org/projects/wakefield/> || [jdk-openjdk-wakefield](https://aur.archlinux.org/packages/jdk-openjdk-wakefield/) (AUR)

### OpenJFX

[OpenJFX](https://wiki.openjdk.java.net/display/OpenJFX/Main) is the open-source implementation of [JavaFX](https://en.wikipedia.org/wiki/JavaFX). You [do not need](https://wiki.openjdk.java.net/display/OpenJFX/Repositories+and+Releases) to install this package if you are using Oracle JDK. This package only concerns users of the open source implementation of Java (OpenJDK project), and its derivatives.

| Version | Runtime Environment and Development Kit | Documentation | Sources |
|---|---|---|---|
| [OpenJFX 28](https://wiki.openjdk.java.net/display/OpenJFX/Main) | [java-openjfx](https://aur.archlinux.org/packages/java-openjfx/) (AUR) | [java-openjfx-doc](https://aur.archlinux.org/packages/java-openjfx-doc/) (AUR) | [java-openjfx-src](https://aur.archlinux.org/packages/java-openjfx-src/) (AUR) |
| [OpenJFX 21](https://wiki.openjdk.java.net/display/OpenJFX/Main) | [java21-openjfx](https://aur.archlinux.org/packages/java21-openjfx/) (AUR) | [java21-openjfx-doc](https://aur.archlinux.org/packages/java21-openjfx-doc/) (AUR) | [java21-openjfx-src](https://aur.archlinux.org/packages/java21-openjfx-src/) (AUR) |
| [OpenJFX 17](https://wiki.openjdk.java.net/display/OpenJFX/Main) | [java17-openjfx](https://aur.archlinux.org/packages/java17-openjfx/) (AUR) | [java17-openjfx-doc](https://aur.archlinux.org/packages/java17-openjfx-doc/) (AUR) | [java17-openjfx-src](https://aur.archlinux.org/packages/java17-openjfx-src/) (AUR) |
| [OpenJFX 11](https://wiki.openjdk.java.net/display/OpenJFX/Main) | [java11-openjfx](https://aur.archlinux.org/packages/java11-openjfx/) (AUR) | [java11-openjfx-doc](https://aur.archlinux.org/packages/java11-openjfx-doc/) (AUR) | [java11-openjfx-src](https://aur.archlinux.org/packages/java11-openjfx-src/) (AUR) |
| [OpenJFX 8](https://wiki.openjdk.java.net/display/OpenJFX/Main) | [java8-openjfx](https://aur.archlinux.org/packages/java8-openjfx/) (AUR) | [java8-openjfx-doc](https://aur.archlinux.org/packages/java8-openjfx-doc/) (AUR) | [java8-openjfx-src](https://aur.archlinux.org/packages/java8-openjfx-src/) (AUR) |

### Other implementations

- **AWS Corretto** — Amazon Web Services' distribution of OpenJDK.
  <https://aws.amazon.com/corretto/> || [amazon-corretto-8](https://aur.archlinux.org/packages/amazon-corretto-8/) (AUR) [amazon-corretto-11](https://aur.archlinux.org/packages/amazon-corretto-11/) (AUR) [amazon-corretto-17](https://aur.archlinux.org/packages/amazon-corretto-17/) (AUR) [amazon-corretto-21-bin](https://aur.archlinux.org/packages/amazon-corretto-21-bin/) (AUR)

- **Azul JDK** — Azul's JDK implementations. Note that the Azul Zulu Builds of OpenJDK are open source, while The Azul Zulu Prime Builds of OpenJDK are a commercial product free for development and evaluation.
  <https://www.azul.com/downloads/> ||

  Zulu: [zulu-8-bin](https://aur.archlinux.org/packages/zulu-8-bin/) (AUR) [zulu-11-bin](https://aur.archlinux.org/packages/zulu-11-bin/) (AUR) [zulu-17-bin](https://aur.archlinux.org/packages/zulu-17-bin/) (AUR) [zulu-21-bin](https://aur.archlinux.org/packages/zulu-21-bin/) (AUR)

  Zulu Prime: [zing-8-bin](https://aur.archlinux.org/packages/zing-8-bin/) (AUR) [zing-17-bin](https://aur.archlinux.org/packages/zing-17-bin/) (AUR) [zing-21-bin](https://aur.archlinux.org/packages/zing-21-bin/) (AUR)

- **Eclipse Adoptium/Temurin** — Eclipse's implementation of JRE/JDK, based on the Hotspot JVM (formerly AdoptOpenJDK). Note that the JRE is known as Eclipse Temurin.
  <https://adoptium.net/> || [jdk-temurin](https://aur.archlinux.org/packages/jdk-temurin/) (AUR) [jdk17-temurin](https://aur.archlinux.org/packages/jdk17-temurin/) (AUR) [jdk11-temurin](https://aur.archlinux.org/packages/jdk11-temurin/) (AUR)

- **IBM Certified** — IBM Semeru Runtime Certified Edition.
  <https://www.ibm.com/semeru-runtimes/downloads> || [jdk11-j9-bin](https://aur.archlinux.org/packages/jdk11-j9-bin/) (AUR)

- **IBM J9** — IBM's implementation of JRE, using OpenJ9 contributions.
  <https://www.ibm.com/support/pages/java-sdk-downloads> || [jdk8-j9-bin](https://aur.archlinux.org/packages/jdk8-j9-bin/) (AUR) [jdk7-j9-bin](https://aur.archlinux.org/packages/jdk7-j9-bin/) (AUR) [jdk7r1-j9-bin](https://aur.archlinux.org/packages/jdk7r1-j9-bin/) (AUR)

- **Liberica JDK** — BellSoft's Liberica JDK implementation.
  <https://bell-sw.com/libericajdk/> || [liberica-jre-8-full-bin](https://aur.archlinux.org/packages/liberica-jre-8-full-bin/) (AUR) [liberica-jdk-8-full-bin](https://aur.archlinux.org/packages/liberica-jdk-8-full-bin/) (AUR) [liberica-jre-11-bin](https://aur.archlinux.org/packages/liberica-jre-11-bin/) (AUR) [liberica-jre-11-full-bin](https://aur.archlinux.org/packages/liberica-jre-11-full-bin/) (AUR) [liberica-jdk-11-bin](https://aur.archlinux.org/packages/liberica-jdk-11-bin/) (AUR) [liberica-jdk-11-full-bin](https://aur.archlinux.org/packages/liberica-jdk-11-full-bin/) (AUR) [liberica-jdk-17-full-bin](https://aur.archlinux.org/packages/liberica-jdk-17-full-bin/) (AUR) [liberica-jdk-21-full-bin](https://aur.archlinux.org/packages/liberica-jdk-21-full-bin/) (AUR)

- **Microsoft OpenJDK** — Microsoft's distribution of OpenJDK.
  <https://www.microsoft.com/openjdk/> || [microsoft-openjdk-11-bin](https://aur.archlinux.org/packages/microsoft-openjdk-11-bin/) (AUR) [microsoft-openjdk-17-bin](https://aur.archlinux.org/packages/microsoft-openjdk-17-bin/) (AUR) [microsoft-openjdk-21-bin](https://aur.archlinux.org/packages/microsoft-openjdk-21-bin/) (AUR)

- **OpenJ9** — Eclipse's implementation of JRE/JDK, based on the J9 JVM, contributed by IBM.
  <https://www.eclipse.org/openj9/> || [jdk-openj9-bin](https://aur.archlinux.org/packages/jdk-openj9-bin/) (AUR) [jdk17-openj9-bin](https://aur.archlinux.org/packages/jdk17-openj9-bin/) (AUR) [jdk11-openj9-bin](https://aur.archlinux.org/packages/jdk11-openj9-bin/) (AUR) [jdk8-openj9-bin](https://aur.archlinux.org/packages/jdk8-openj9-bin/) (AUR)

- **Oracle JDK** — Oracle's commercially licensed build of OpenJDK. Note that some versions are only available via manual download, which requires to sign the OTN agreement and create an Oracle account.
  <https://www.oracle.com/java/technologies/downloads/> ||

  JRE: [jre](https://aur.archlinux.org/packages/jre/) (AUR) [jre-lts](https://aur.archlinux.org/packages/jre-lts/) (AUR) [jre11](https://aur.archlinux.org/packages/jre11/) (AUR) [jre8](https://aur.archlinux.org/packages/jre8/) (AUR) [jre7](https://aur.archlinux.org/packages/jre7/) (AUR)

  JDK: [jdk](https://aur.archlinux.org/packages/jdk/) (AUR) [jdk-lts](https://aur.archlinux.org/packages/jdk-lts/) (AUR) [jdk11](https://aur.archlinux.org/packages/jdk11/) (AUR) [jdk8](https://aur.archlinux.org/packages/jdk8/) (AUR) [jdk7](https://aur.archlinux.org/packages/jdk7/) (AUR)

> **Tip:** 32-bit versions of Oracle JDK can be found by prefixing `bin32-`, e.g. [bin32-jre](https://aur.archlinux.org/packages/bin32-jre/) (AUR). They use [java32-runtime-common](https://aur.archlinux.org/packages/java32-runtime-common/) (AUR), which functions as [java-runtime-common](https://archlinux.org/packages/?name=java-runtime-common) by suffixing with `32`, e.g. `java32`. The same analogy applies to [java32-environment-common](https://aur.archlinux.org/packages/java32-environment-common/) (AUR), which is only used by 32-bit JDK packages.

### Development tools

For integrated development environments, see [List of applications/Utilities#Integrated development environments](List_of_applications/Utilities/development.md#integrated-development-environments) and the [Java IDEs](List_of_applications/Utilities/development.md#java-ides) subsection specifically.

To discourage reverse engineering an obfuscator like [proguard](https://aur.archlinux.org/packages/proguard/) (AUR) can be used.

#### Decompilers

- **CFR** — Java decompiler, supporting modern features of Java 9, 10 and beyond.
  <https://www.benf.org/other/cfr/> || [cfr](https://archlinux.org/packages/?name=cfr)

- **Fernflower** — Analytical decompiler for Java, developed as part of [IntelliJ IDEA](List_of_applications/Utilities/development.md#java-ides).
  <https://github.com/JetBrains/intellij-community/tree/master/plugins/java-decompiler/engine> || [fernflower-git](https://aur.archlinux.org/packages/fernflower-git/) (AUR)

- **Vineflower** — Java decompiler forked from Fernflower, aiming to improve code quality. Also available as an [IntelliJ IDEA](List_of_applications/Utilities/development.md#java-ides) plugin.
  <https://github.com/Vineflower/vineflower> || [vineflower](https://aur.archlinux.org/packages/vineflower/) (AUR)

- **Krakatau** — Java decompiler, assembler, and disassembler.
  <https://github.com/Storyyeller/Krakatau> || [krakatau-git](https://aur.archlinux.org/packages/krakatau-git/) (AUR)

- **Procyon decompiler** — Experimental Java decompiler, inspired by ILSpy and Mono.Cecil.
  <https://bitbucket.org/mstrobel/procyon/wiki/Java%20Decompiler> || [procyon-decompiler](https://archlinux.org/packages/?name=procyon-decompiler)

- **Java Decompiler (JD-Core)** — Popular Java decompiler providing a GUI (see JD-GUI) and supporting Java 1-10.
  <https://java-decompiler.github.io/> || [jd-core-java](https://aur.archlinux.org/packages/jd-core-java/) (AUR)

- **Jadx** — Android DEX to Java decompiler with an optional GUI (see Jadx-GUI).
  <https://github.com/skylot/jadx> || [jadx](https://archlinux.org/packages/?name=jadx)

- **[JAD](https://en.wikipedia.org/wiki/JAD_%28software%29)** — Unmaintained Java decompiler (last release 2006).
  <https://varaneckas.com/jad> || [jad](https://archlinux.org/packages/?name=jad)

#### GUI Frontends

- **Bytecode Viewer** — Java reverse engineering suite, including a decompiler, editor and debugger; Frontend for CFR/Fernflower/Procyon.
  <https://bytecodeviewer.com> || [bytecode-viewer](https://aur.archlinux.org/packages/bytecode-viewer/) (AUR)

- **Recaf** — An easy to use modern Java bytecode editor that abstracts away the complexities of Java programs; Frontend for CFR/Fernflower/Procyon.
  <https://www.coley.software/Recaf/> || [recaf-bin](https://aur.archlinux.org/packages/recaf-bin/) (AUR)

- **Java Decompiler (JD-GUI)** — Popular Java decompiler providing a GUI and supporting Java 1-10; Frontend for JD-Core.
  <https://java-decompiler.github.io/> || [jd-gui](https://aur.archlinux.org/packages/jd-gui/) (AUR)

- **Jadx-GUI** — Android APK DEX to Java decompiler with an optional GUI; Frontend for Jadx.
  <https://github.com/skylot/jadx> || [jadx](https://archlinux.org/packages/?name=jadx)

- **Luyten** — An Open Source Java Decompiler Gui; Frontend for Procyon.
  <https://github.com/deathmarine/Luyten> || [luyten](https://aur.archlinux.org/packages/luyten/) (AUR)

## Switching between JVM

The helper script *archlinux-java* (package : [java-runtime-common](https://archlinux.org/packages/?name=java-runtime-common)) provides such functionalities:

```
archlinux-java <COMMAND>

COMMAND:
status          List installed Java environments and enabled one
get             Return the short name of the Java environment set as default
set <JAVA_ENV>  Force <JAVA_ENV> as default
unset           Unset current default Java environment
fix             Fix an invalid/broken default Java environment configuration
```

### List compatible Java environments installed

Example:

`$ archlinux-java status`
```
Available Java environments:
   java-11-openjdk (default)
   java-8-openjdk/jre
```

Note the `(default)` denoting that `java-11-openjdk` is currently set as default. Invocation of `java` and other binaries will rely on this Java install. Also note on the previous output that only the JRE part of OpenJDK 8 is installed here.

### Change default Java environment

```
# archlinux-java set JAVA_ENV_NAME
```

Example:

```
# archlinux-java set java-8-openjdk/jre
```

> **Tip:** To see the available environment names, use `archlinux-java status`.

Note that `archlinux-java` will not let you set an invalid Java environment. In the previous example, [jre8-openjdk](https://archlinux.org/packages/?name=jre8-openjdk) is installed but [jdk8-openjdk](https://archlinux.org/packages/?name=jdk8-openjdk) is **not** so trying to set `java-8-openjdk` will fail:

`# archlinux-java set java-8-openjdk`
```
'/usr/lib/jvm/java-8-openjdk' is not a valid Java environment path
```

### Unsetting the default Java environment

There should be no need to unset a Java environment as packages providing them should take care of this. Still should you want to do so, just use command `unset`:

```
# archlinux-java unset
```

### Fixing the default Java environment

If an invalid Java environment link is set, calling the `archlinux-java fix` command tries to fix it. Also note that if no default Java environment is set, this will look for valid ones and try to set it for you. Officially supported package "OpenJDK 8" will be considered first in this order, then other installed environments.

```
# archlinux-java fix
```

### Launching an application with the non-default Java version

If you want to launch an application with another version of Java than the default one (for example if you have both versions 18—the default—and 11 installed on your system, and you want to use Java 11), you can wrap your application in a small shell script to locally change the default path of Java:

```
#!/bin/sh

export PATH="/usr/lib/jvm/java-11-openjdk/bin/:$PATH"
exec /path/to/application "$@"
```

For a [systemd](Systemd.md) service you can append `JAVA_HOME` to environment variables in the [drop-in file](Systemd.md#drop-in-files):

`/etc/systemd/system/unit.d/override.conf`
```
[Service]
Environment=JAVA_HOME=/usr/lib/jvm/java-11-openjdk
```

## Package pre-requisites to support archlinux-java

> **Note:** This info also applies to `archlinux32-java` for 32-bit Java packages, with the proper inclusion of `32` to the package/executable names, where applicable.

This section is targeted at packagers willing to provide packages in the [AUR](https://wiki.archlinux.org/title/Arch_User_Repository) for an alternate JVM and be able to integrate with the Arch Linux JVM scheme (i.e. to be compatible with `archlinux-java`); to do so, packages should:

- Place all files under `/usr/lib/jvm/java-${JAVA_MAJOR_VERSION}-${VENDOR_NAME}`
- Ensure all executables for which [java-runtime-common](https://archlinux.org/packages/?name=java-runtime-common) and [java-environment-common](https://archlinux.org/packages/?name=java-environment-common) provide links are available in the corresponding package
- Ship links from `/usr/bin` to executables, only if these links do not already belong to [java-runtime-common](https://archlinux.org/packages/?name=java-runtime-common) and [java-environment-common](https://archlinux.org/packages/?name=java-environment-common)
- Suffix man pages with `-${VENDOR_NAME}${JAVA_MAJOR_VERSION}` to prevent conflicts (see [jre8-openjdk](https://archlinux.org/packages/?name=jre8-openjdk) file list where man pages are suffixed with `-openjdk8`)
- Do not declare any [conflicts](https://wiki.archlinux.org/title/PKGBUILD#conflicts) nor [replaces](https://wiki.archlinux.org/title/PKGBUILD#replaces) with other JDKs, `java-runtime`, `java-runtime-headless` nor `java-environment`
- Use script `archlinux-java` in *install functions* to set the Java environment as default **if no other valid Java environment is already set** (ie: package **should not force** install as default). See [officially supported Java environment package sources](https://gitlab.archlinux.org/archlinux/packaging/packages/java-openjdk) for examples

Also please note that:

- Packages that need **any** Java environment should declare dependency on `java-runtime`, `java-runtime-headless` or `java-environment` as usual
- Packages that need a **specific Java vendor** should declare dependency on the corresponding package
- OpenJDK packages now declare `provides="java-runtime-openjdk=${pkgver}"` etc. This enables a third-party package to declare dependency on an OpenJDK without specifying a version

## Tips and tricks

> **Note:**
> - Suggestions in this section are applicable to all applications, using explicitly installed (external) Java runtime environment. Some applications are bundled with own (private) runtime environment or use own mechanics for GUI, font rendering, etc., so none of written below is guaranteed to work.
> - Some applications, like remote JetBrains IDEs or code decompilers, will fail to start or run incorrectly with settings that change the Swing platform, Gtk version or the rendering pipeline.

Behavior of most Java applications can be controlled by supplying predefined [environment variables](Environment_variables.md) to the Java runtime. A way to do it consists of adding the following environment variable:[\[1\]](https://bbs.archlinux.org/viewtopic.php?id=72892)

```
export JDK_JAVA_OPTIONS="-D<option 1> -D<option 2>..."
```

For example, to use system anti-aliased fonts and make swing use the GTK look and feel:

```
export JDK_JAVA_OPTIONS='-Dawt.useSystemAAFontSettings=on -Dswing.aatext=true -Dswing.defaultlaf=com.sun.java.swing.plaf.gtk.GTKLookAndFeel'
```

Three such variables exist, the options which are explained later in the table below take priority.

|  |  |
|---|---|
| `JAVA_TOOL_OPTIONS` | Affects applications as well as tools like javac or the jshell. |
| `JDK_JAVA_OPTIONS` | Affects applications (everything started via the java command). Requires Java 9. |
| (command line options) | Arguments specified before the "class name" argument are Java options. |
| `_JAVA_OPTIONS` | The old way, affects applications and tools. |

### Better font rendering

Both closed source and open source implementations of Java are known to have improperly implemented anti-aliasing of fonts. This can be fixed with the following options: `-Dawt.useSystemAAFontSettings=on`, `-Dswing.aatext=true`

See [Java Runtime Environment fonts](Java_Runtime_Environment_fonts.md) for more detailed information.

### Silence 'Picked up JDK_JAVA_OPTIONS' message on command line

Setting the `JDK_JAVA_OPTIONS` [environment variable](Environment_variables.md) makes java (openjdk) write messages like 'Picked up JDK_JAVA_OPTIONS=...' to stderr. To suppress those messages in your terminal you can unset the environment variable and alias java in your [shell configuration file](Command-line_shell.md#configuration-files) to pass those same options as command line arguments:

```
SILENT_JAVA_OPTIONS="$JDK_JAVA_OPTIONS"
unset JDK_JAVA_OPTIONS
alias java='java "$SILENT_JAVA_OPTIONS"'
```

### GTK LookAndFeel

If your Java programs look ugly, you may want to set up the default look and feel for the swing components:

```
swing.defaultlaf=com.sun.java.swing.plaf.gtk.GTKLookAndFeel
```

Some Java programs insist on using the cross platform Metal look and feel. In some of these cases you can force these applications to use the GTK look and feel by setting the following property:

```
swing.crossplatformlaf=com.sun.java.swing.plaf.gtk.GTKLookAndFeel
```

### HiDPI

Depending on the GUI framework, [HiDPI#Java applications](HiDPI.md#java-applications) can be enabled using different methods.

## Troubleshooting

### MySQL

Since JDBC drivers often use the port in the URL to establish a connection to the database, it is considered "remote" (i.e., by default, MySQL does not listen on the port) even though they may be running on the same host. Thus, to use JDBC and MySQL, you should enable remote access to MySQL, following the instructions in [MariaDB#Grant remote access](MariaDB.md#grant-remote-access).

### IntelliJ IDEA

If IntelliJ IDEA outputs `The selected directory is not a valid home for JDK` with the system Java SDK path, you may have to install a different JDK package and select it as IDEA's JDK.

### Impersonate another window manager

You may use the [wmname](https://archlinux.org/packages/?name=wmname) from [suckless.org](https://tools.suckless.org/x/wmname) to make the JVM believe you are running a different window manager. This may solve a rendering issue of Java GUIs occurring in window managers like [Awesome](Awesome.md) or [Dwm](Dwm.md) or [Ratpoison](Ratpoison.md). This works because the JVM contains a hard-coded list of known, non-re-parenting window managers. For maximum irony, some users prefer to impersonate `LG3D`, the non-re-parenting window manager [written by Sun, in Java](https://en.wikipedia.org/wiki/Project_Looking_Glass). Try setting `compiz`, `Metacity` or `LG3D`.

```
$ wmname window_manager_name
```

You must restart the application in question after issuing the wmname command.

Alternatively, the [javaagent JavaMatePatch](https://github.com/zheludkovm/JavaMatePatch), created to set the WM name in [MATE](MATE.md) and resolve the bug with java swing apps working incorrectly when launched in full screen, can be used. Add `-javaagent:JavaMatePatch-1.0.0-SNAPSHOT.jar=window_manager_name` to the java options to use it.

### Illegible fonts

In addition to the suggestions mentioned below in [#Better font rendering](Java.md#better-font-rendering), some fonts may still not be legible afterwards. If this is the case, there is a good chance Microsoft fonts are being used. Install [ttf-ms-fonts](https://aur.archlinux.org/packages/ttf-ms-fonts/) (AUR).

### Missing text in some applications

If some applications are completely missing texts it may help to use the options under [#Tips and tricks](Java.md#tips-and-tricks) as suggested in [FS#40871](https://bugs.archlinux.org/task/40871).

### Gray window, applications not resizing with WM, menus immediately closing

The standard Java GUI toolkit has a hard-coded list of "non-reparenting" window managers. If using one that is not on that list, there can be some problems with running some Java applications. One of the most common problems is "gray blobs", when the Java application renders as a plain gray box instead of rendering the GUI. Another one might be menus responding to your click, but closing immediately.

There are several things that may help:

- See [#Impersonate another window manager](Java.md#impersonate-another-window-manager).
- Set the `_JAVA_AWT_WM_NONREPARENTING=1` [environment variable](Environment_variables.md).
- For later versions, set the `AWT_TOOLKIT=MToolkit` [environment variable](Environment_variables.md).
- For [xmonad](Xmonad.md), use [SetWMName](https://wiki.haskell.org/Xmonad/Frequently_asked_questions#Using_SetWMName). However, its effect may be canceled when also using `XMonad.Hooks.EwmhDesktops`. In this case, appending `>> setWMName "LG3D"` to the `LogHook` may help.

For more information, see [Problems with Java applications, Applet java console](https://wiki.haskell.org/Xmonad/Frequently_asked_questions#Problems_with_Java_applications.2C_Applet_java_console).

### System freezes when debugging JavaFX Applications

If your system freezes while debugging a JavaFX Application, you can try to supply the JVM option `-Dsun.awt.disablegrab=true`.

See <https://bugs.java.com/bugdatabase/view_bug?bug_id=6714678>

### JavaFX's MediaPlayer constructor throws an exception

Creating instance of MediaPlayer class from JavaFX's sound modules might throw following exception (both Oracle JDK and OpenJDK)

```
... (i.e. FXMLLoader construction exceptions) ...
Caused by: MediaException: UNKNOWN : com.sun.media.jfxmedia.MediaException: Could not create player! : com.sun.media.jfxmedia.MediaException: Could not create player!
 at javafx.scene.media.MediaException.exceptionToMediaException(MediaException.java:146)
 at javafx.scene.media.MediaPlayer.init(MediaPlayer.java:511)
 at javafx.scene.media.MediaPlayer.<init>(MediaPlayer.java:414)
 at <constructor call>
...
```

which is a result of some incompatibilities of JavaFX with modern [ffmpeg](https://archlinux.org/packages/?name=ffmpeg) build delivered within Arch Linux repository.

Working solution is to install [ffmpeg-compat-55](https://aur.archlinux.org/packages/ffmpeg-compat-55/) (AUR). Alternatively, installing [ffmpeg3.4](https://aur.archlinux.org/packages/ffmpeg3.4/) (AUR) may work if the previous version fails to build.

See <https://www.reddit.com/r/archlinux/comments/70o8o6/using_a_javafx_mediaplayer_in_arch/>

### Java applications cannot open external links

If a Java application is not able to open a link to, for example, your web browser, install [gvfs](https://archlinux.org/packages/?name=gvfs). This is required by the `Desktop.Action.BROWSE` method. See [\[2\]](https://bugs.launchpad.net/ubuntu/+source/openjdk-8/+bug/1574879/comments/2) An application printing the error message `java.lang.UnsupportedOperationException: The BROWSE action is not supported on the current platform!` is a solid indicator for this problem.

### Error initializing QuantumRenderer: no suitable pipeline found

Possible issues / solutions:

- GTK2 is missing. Install [gtk2](https://aur.archlinux.org/packages/gtk2/) (AUR)
- OpenJFX is missing. Install [java-openjfx](https://aur.archlinux.org/packages/java-openjfx/) (AUR)
