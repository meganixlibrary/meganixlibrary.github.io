---
title: "Privilege elevation for graphical applications"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Privilege_elevation_for_graphical_applications"
license: "GFDL-1.3-or-later"
categories: ["Graphical user interfaces", "Security"]
revision: 873881
updated: "2026-05-13"
---

# Privilege elevation for graphical applications

**Related articles**

- [Session](General_troubleshooting.md#session-permissions)
- [Sudo](Sudo.md)
- [Users and groups](Users_and_groups.md)

This article provides methods for using graphical applications to perform privileged tasks such as mounting filesystems, partitioning drives, and editing system files. Running the entire graphical application as [root](Users_and_groups.md#overview) should be avoided because:

- It could inadvertently modify file permissions in your home directory.
- Most of the graphical code has not been audited to run with higher permissions.

## Perform privileged actions in GUI applications

### Privilege elevation with polkit

[polkit](Polkit.md) allows unprivileged GUI applications to perform certain prearranged actions that require special permissions. If the application comes with *polkit* support, and there is a functioning *polkit* agent, then you should automatically be prompted for credentials when necessary.

To find applications on your system that support *polkit*, you can start by seeing what packages require it in `pacman -Qi polkit`. Additionally, each supporting application installs one or more policy into `/usr/share/polkit-1/actions/`. Some *polkit* programs are user-facing applications such as [gparted](https://archlinux.org/packages/?name=gparted), whereas others are shared utilities used by other applications. As an example, many [file managers](File_manager_functionality.md) use [udisks2](https://archlinux.org/packages/?name=udisks2) or [gvfs](https://archlinux.org/packages/?name=gvfs) to mount filesystems upon request.

### File editing

These are application-agnostic methods for editing files not normally accessible and/or writable.

#### sudoedit

For one-off edits to system files, [sudoedit](Sudo.md#editing-files) can be used to edit a temporary unprivileged copy in your editor.

#### GVFS

Access to privileged files and directories is possible through [GVFS](File_manager_functionality.md#mounting) by specifying the `admin` [backend](https://wiki.gnome.org/Projects/gvfs/backends) in the URI scheme[\[1\]](https://bugzilla.redhat.com/show_bug.cgi?id=1274451#c27)[\[2\]](https://bugzilla.gnome.org//show_bug.cgi?id=772875#c2), e.g.:

```
$ nautilus admin:///root/
```

or

```
$ gedit admin:///etc/fstab
```

> **Tip:** This can also be done from the application location bar/file selector: e.g. in [nautilus](https://archlinux.org/packages/?name=nautilus) or [gedit](https://archlinux.org/packages/?name=gedit), type `Ctrl+l` and then prepend the `admin://` scheme to the resource path. The same effect can be attained via the [Other locations](https://wiki.gnome.org/Apps/Files?action=AttachFile&do=get&target=network.png) server address bar.

#### kio-admin

[KIO Admin Worker](https://invent.kde.org/system/kio-admin) provides an `admin://` URI within supported KIO applications [such as Dolphin](https://security.opensuse.org/2025/02/21/kio-admin-admittance.html#integration-of-kio-admin-into-the-dolphin-file-manager), allowing privileged file operations.

[Install](Help/Reading.md#installation-of-packages) [kio-admin](https://archlinux.org/packages/?name=kio-admin) to gain support for this functionality.

## Run GUI applications as root

> **Warning:** All of the following methods have security implications that users should be aware of. As [described](https://bugzilla.gnome.org//show_bug.cgi?id=772875#c5) by Emmanuele Bassi, a GNOME developer:
>
> \[...\] there are no \*real\*, substantiated, technological reasons why anybody should run a GUI application as root. By running GUI applications as an admin user you are literally running millions of lines of code that have not been audited properly to run under elevated privileges; you are also running code that will touch files inside your $HOME and may change their ownership on the file system; connect, via IPC, to even more running code, etc.
>
> You are opening up a massive, gaping security hole \[...\].

### Xorg

By default, and for security reasons, root will be unable to connect to a non-root user's [X server](Xorg.md). There are multiple ways of allowing root to do so however, if necessary.

#### Polkit

The proper, recommended way to run GUI applications under X with elevated privileges is to create a [Polkit](Polkit.md) policy, as shown in [this forum post](https://bbs.archlinux.org/viewtopic.php?pid=999328#p999328).

This should however "only be used for legacy programs", as [pkexec(1)](https://man.archlinux.org/man/pkexec.1) reminds. Applications should rather "defer the privileged operations to an auditable, self-contained, **minimal** piece of code that gets executed after doing a privilege escalation, and gets dropped when not needed"[\[3\]](https://bugzilla.gnome.org//show_bug.cgi?id=772875#c5). This may be the object of a bug report to the upstream project.

#### Punctual methods

These methods wrap the application in an elevation framework and drop the acquired privileges once it exits:

- [kdesu(1)](https://man.archlinux.org/man/kdesu.1) (from [kde-cli-tools](https://archlinux.org/packages/?name=kde-cli-tools))

```
$ kdesu application
```

- [sudo](Sudo.md) (must be [properly configured](Sudo.md#configuration))

```
$ sudo application
```

- [sux](https://aur.archlinux.org/packages/sux/) (AUR) (wrapper around su which will transfer your X credentials)

```
$ sux root application
```

#### Alternate methods

These methods will allow root to connect to a non-root user's X server, but present varying levels of security risks, especially if you run ssh. If you are behind a firewall, you may consider them to be safe enough for your requirements.

##### Xhost

[Xhost](Xhost.md) can be used to temporarily allow root access.

##### Permanently allow root access

**Method 1**: Add the line

```
session         optional        pam_xauth.so
```

to both `/etc/pam.d/su` and `/etc/pam.d/su-l`. Then switch to your root user using `su` or `su -`.

**Method 2**: Globally in `/etc/profile`

Add the following line to `/etc/profile`:

`/etc/profile`
```
export XAUTHORITY=/home/username/.Xauthority
```

This will permanently allow root to connect to a non-root user's X server.

Or, merely specify a particular app:

```
# XAUTHORITY=/home/username/.Xauthority appname
```

where `appname` is the name of the particular app. (e.g. *kwrite*)

### Wayland

Trying to run a graphical application as root via [su](Su.md), [sudo](Sudo.md) or [pkexec](Polkit.md) in a Wayland session (e.g. [GParted](Parted.md) or [Gedit](GNOME/Gedit.md)), will fail with an error similar to this:

`# gedit`
```
No protocol specified
Unable to init server: Could not connect: Connection refused

(gedit:2349): Gtk-WARNING **: cannot open display: :0
```

#### Wayland applications

This section pertains only to native Wayland applications which are [not running under XWayland](Wayland.md#detect-xwayland-applications).

#### Using sudo -E

You can launch an application with:

```
$ sudo -E program
```

which preserves environment variables like WAYLAND_DISPLAY.

If you want the HOME environment variable to be set to the target user, use:

```
$ sudo -EH program
```

See [sudo(8)](https://man.archlinux.org/man/sudo.8).

#### Using pkexec

You can launch a GUI application with:

```
$ pkexec env WAYLAND_DISPLAY="$XDG_RUNTIME_DIR/$WAYLAND_DISPLAY" XDG_RUNTIME_DIR=/run/user/0 program
```

This preserves the WAYLAND_DISPLAY environment variable.

#### XWayland

Under XWayland, [Xorg workarounds](Privilege_elevation_for_graphical_applications.md#xorg) do not work anymore as the default has been made to only allow the user who started the X server to connect clients to it (see the [bug report](https://bugzilla.redhat.com/show_bug.cgi?id=1266771) and [the](https://gitlab.freedesktop.org/xorg/xserver/-/commit/c4534a3) [upstream](https://gitlab.freedesktop.org/xorg/xserver/-/commit/4b4b908) [commits](https://gitlab.freedesktop.org/xorg/xserver/-/commit/76636ac) it refers to).

One workaround is to use [xhost](Xhost.md) to temporarily allow the root user to access the local user's X session[\[4\]](https://bugzilla.redhat.com/show_bug.cgi?id=1274451#c64). To do so, execute the following command as the current (unprivileged) user:

```
$ xhost si:localuser:root
```

To remove this access after the application has been closed:

```
$ xhost -si:localuser:root
```
