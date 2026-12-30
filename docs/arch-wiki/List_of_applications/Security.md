---
title: "List of applications/Security"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/List_of_applications/Security"
license: "GFDL-1.3-or-later"
aliases: ["List of Applications/Security"]
categories: ["Applications", "Security", "Lists of software"]
revision: 888630
updated: "2026-10-24"
---

# List of applications/Security

[Documents](Documents.md) – [Internet](Internet.md) – [Multimedia](Multimedia.md) – [Science](Science.md) – Security – [Utilities](Utilities.md) – [Other](Other.md)

For detailed guides, see the main ArchWiki page, [Security](../Security.md).

## Network security

See also [Wikipedia:Comparison of packet analyzers](https://en.wikipedia.org/wiki/Comparison_of_packet_analyzers).

- **airgeddon** — Multi-use bash script to audit wireless networks
  <https://github.com/v1s1t0r1sh3r3/airgeddon> || [airgeddon](https://aur.archlinux.org/packages/airgeddon/) (AUR)

- **bettercap** — Swiss army knife for network attacks and monitoring.
  <https://www.bettercap.org/> || [bettercap](https://archlinux.org/packages/?name=bettercap)

- **[dsniff](https://en.wikipedia.org/wiki/dSniff)** — Collection of tools for network auditing and penetration testing.
  <https://www.monkey.org/~dugsong/dsniff/> || [dsniff](https://archlinux.org/packages/?name=dsniff)

- **[Ettercap](https://en.wikipedia.org/wiki/Ettercap_%28software%29)** — Multipurpose Network sniffer/analyser/interceptor/logger.
  <https://www.ettercap-project.org/> || CLI: [ettercap](https://archlinux.org/packages/?name=ettercap), GUI: [ettercap-gtk](https://archlinux.org/packages/?name=ettercap-gtk)

- **hping** — Command-line oriented TCP/IP packet assembler/analyzer.
  <https://www.hping.org/> || [hping](https://archlinux.org/packages/?name=hping)

- **[justniffer](https://en.wikipedia.org/wiki/justniffer)** — Network protocol analyzer that captures network traffic and produces logs in a customized way, can emulate Apache web server log files, track response times and extract all "intercepted" files from the HTTP traffic.
  <https://sourceforge.net/projects/justniffer/> || [justniffer](https://aur.archlinux.org/packages/justniffer/) (AUR)

- **Kismet** — 802.11 layer2 wireless network detector, sniffer, and intrusion detection system.
  <https://www.kismetwireless.net/> || [kismet](https://archlinux.org/packages/?name=kismet)

- **Nemesis** — Command-line network packet crafting and injection utility.
  <https://nemesis.sourceforge.net/> || [nemesis](https://aur.archlinux.org/packages/nemesis/) (AUR)

- **[Nmap](../Nmap.md)** — Security scanner used to discover hosts and services on a computer network, thus creating a "map" of the network.
  <https://nmap.org/> || CLI: [nmap](https://archlinux.org/packages/?name=nmap), GUI: [zenmap](https://archlinux.org/packages/?name=zenmap)

- **ooniprobe-cli** — Official OONI Probe CLI for detecting internet censorship, website blocking, and traffic manipulation.
  <https://ooni.org/> || [ooniprobe-cli](https://aur.archlinux.org/packages/ooniprobe-cli/) (AUR)

- **reaction** — A daemon that scans program outputs for repeated patterns, and takes action. A lightweight alternative to fail2ban.
  <https://framagit.org/ppom/reaction> || [reaction](https://aur.archlinux.org/packages/reaction/) (AUR)

- **[Snort](../Snort.md)** — Network intrusion prevention and detection system.
  <https://www.snort.org/> || [snort](https://aur.archlinux.org/packages/snort/) (AUR)

- **ssh-audit** — SSH configuration auditing.
  <https://github.com/jtesta/ssh-audit/> || [ssh-audit](https://archlinux.org/packages/?name=ssh-audit)

- **[Sshguard](../Sshguard.md)** — Daemon that protects SSH and other services against brute-force attacks, similar to Fail2ban.
  <https://www.sshguard.net/> || [sshguard](https://archlinux.org/packages/?name=sshguard)

- **[Suricata](../Suricata.md)** — High performance Network IDS, IPS and Network Security Monitoring engine.
  <https://suricata.io/> || [suricata](https://aur.archlinux.org/packages/suricata/) (AUR)

- **[Xplico](https://en.wikipedia.org/wiki/Xplico)** — Network forensics analysis tool (NFAT), which is a software that reconstructs the contents of acquisitions performed with a packet sniffer.
  <https://www.xplico.org/> || [xplico](https://aur.archlinux.org/packages/xplico/) (AUR)

- **Zeek** — Powerful network analysis framework that is much different from the typical IDS you may know.
  <https://zeek.org/> || [zeek](https://aur.archlinux.org/packages/zeek/) (AUR)

## Firewall management

See [nftables#Front-ends](../Nftables.md#front-ends) (or [iptables#Front-ends](../Iptables.md#front-ends) for the legacy framework).

## Threat and vulnerability detection

- **AFICK** — Security tool that allows to monitor the changes on your file systems, and so can detect intrusions.
  <https://afick.sourceforge.net/> || [afick](https://aur.archlinux.org/packages/afick/) (AUR)

- **Chipsec** — a framework for analyzing platform level security of hardware, devices, system firmware, low-level protection mechanisms, and the configuration of various platform components.It contains a set of modules, including simple tests for hardware protections and correct configuration, tests for vulnerabilities in firmware and platform components, security assessment and fuzzing tools for various platform devices and interfaces, and tools acquiring critical firmware and device artifacts.
  <https://chipsec.github.io/> || [chipsec-git](https://aur.archlinux.org/packages/chipsec-git/) (AUR), [chipsec-dkms-git](https://aur.archlinux.org/packages/chipsec-dkms-git/) (AUR)

- **[Lynis](https://en.wikipedia.org/wiki/Lynis)** — Security and system auditing tool to harden Unix/Linux systems.
  <https://cisofy.com/lynis/> || [lynis](https://archlinux.org/packages/?name=lynis)

- **[Metasploit Framework](../Metasploit_Framework.md)** — An advanced open-source platform for developing, testing, and using exploit code.
  <https://www.metasploit.com/> || [metasploit](https://archlinux.org/packages/?name=metasploit)

- **[Nessus](../Nessus.md)** — Comprehensive vulnerability scanning program.
  <https://www.tenable.com/products/nessus> || [nessus](https://aur.archlinux.org/packages/nessus/) (AUR)

- **[OpenVAS](../OpenVAS.md)** — Framework of several services and tools offering a comprehensive and powerful vulnerability scanning and vulnerability management solution. FOSS Nessus fork.
  <https://www.openvas.org/> || [openvas-scanner](https://aur.archlinux.org/packages/openvas-scanner/) (AUR)

- **OSSEC** — Open Source Host-based Intrusion Detection System that performs log analysis, file integrity checking, policy monitoring, rootkit detection, real-time alerting and active response.
  <https://ossec.net/> || [ossec-hids-local](https://aur.archlinux.org/packages/ossec-hids-local/) (AUR), [ossec-hids-server](https://aur.archlinux.org/packages/ossec-hids-server/) (AUR), [ossec-hids-agent](https://aur.archlinux.org/packages/ossec-hids-agent/) (AUR)

- **[OWASP ZAP](https://en.wikipedia.org/wiki/OWASP_ZAP)** — Web application security scanner.
  <https://www.zaproxy.org/> || [zaproxy](https://archlinux.org/packages/?name=zaproxy)

- **Samhain** — Host-based intrusion detection system (HIDS) provides file integrity checking and log file monitoring/analysis, as well as rootkit detection, port monitoring, detection of rogue SUID executables, and hidden processes.
  <https://www.la-samhna.de/samhain/index.html> || [samhain-client](https://aur.archlinux.org/packages/samhain-client/) (AUR), [samhain-server](https://aur.archlinux.org/packages/samhain-server/) (AUR), [samhain-standalone](https://aur.archlinux.org/packages/samhain-standalone/) (AUR)

- **[Tiger](https://en.wikipedia.org/wiki/Tiger_%28security_software%29)** — Security tool that can be used both as a security audit and intrusion detection system.
  <https://www.nongnu.org/tiger/> || [tiger](https://aur.archlinux.org/packages/tiger/) (AUR)

- **[Tripwire](https://en.wikipedia.org/wiki/Open_Source_Tripwire)** — Intrusion detection system.
  <https://github.com/Tripwire/tripwire-open-source> || [tripwire-git](https://aur.archlinux.org/packages/tripwire-git/) (AUR)

## File security

- **[AIDE](../AIDE.md)** — File and directory integrity checker.
  <https://aide.github.io> || [aide](https://aur.archlinux.org/packages/aide/) (AUR)

- **[Logwatch](../Logwatch.md)** — Customizable log analysis system.
  <https://sourceforge.net/projects/logwatch/> || [logwatch](https://archlinux.org/packages/?name=logwatch)

## Anti malware

- **[ClamAV](../ClamAV.md)** — Open source antivirus engine for detecting trojans, viruses, malware & other malicious threats.
  <https://www.clamav.net/> || [clamav](https://archlinux.org/packages/?name=clamav)

- **ClamTk** — Graphical front-end for ClamAV using Perl and Gtk libraries. It is designed to be an easy-to-use, lightweight, on-demand antivirus scanner for Linux systems.
  <https://gitlab.com/dave_m/clamtk/> || [clamtk](https://archlinux.org/packages/?name=clamtk), Nautilus plugin: [clamtk-gnome](https://aur.archlinux.org/packages/clamtk-gnome/) (AUR), Thunar plugin: [thunar-sendto-clamtk](https://aur.archlinux.org/packages/thunar-sendto-clamtk/) (AUR)

- **ClamUI** — Modern graphical front-end for ClamAV.
  <https://clamui.com/> || [clamui](https://archlinux.org/packages/?name=clamui)

- **Hostsblock** — A script that downloads, sorts, and compiles multiple ad- and malware-blocking `hosts` files.
  <https://gaenserich.github.io/hostsblock/> || [hostsblock](https://aur.archlinux.org/packages/hostsblock/) (AUR)

- **Lenspect** — Lightweight security threat scanner powered by VirusTotal.
  <https://github.com/vmkspv/lenspect> || [lenspect](https://aur.archlinux.org/packages/lenspect/) (AUR)

- **Linux Malware Detect** — Malware scanner designed around the threats faced in shared hosted environments.
  <https://www.rfxn.com/projects/linux-malware-detect/> || [maldet](https://aur.archlinux.org/packages/maldet/) (AUR)

- **[Rootkit Hunter](../Rkhunter.md)** — Checks machines for the presence of rootkits and other unwanted tools.
  <https://rkhunter.sourceforge.net/> || [rkhunter](https://archlinux.org/packages/?name=rkhunter)

## Screen lockers

See also [Session lock](../Session_lock.md).

> **Warning:** Only *sflock*, *physlock*, *Cinnamon Screensaver* and *MATE Screensaver* are able to block tty access. See [Xorg#Block TTY access](../Xorg.md#block-tty-access) on how to manually block tty access.

### Console

- **physlock** — Screen and console locker.
  <https://github.com/xyb3rt/physlock> || [physlock](https://aur.archlinux.org/packages/physlock/) (AUR)

- **vlock** — TTY locker. A mirror of the [original vlock](https://lists.archlinux.org/archives/list/aur-general@lists.archlinux.org/message/UUI4XXDA5RMOTYOQJUYCES33LE4VY2U5/) is available at [github](https://github.com/legionus/kbd).
  <https://kbd-project.org/> || [kbd](https://archlinux.org/packages/?name=kbd)

### Wayland

- **gtklock** — GTK-based lockscreen for Wayland.
  <https://github.com/jovanlanik/gtklock> || [gtklock](https://archlinux.org/packages/?name=gtklock)

- **swaylock** — Screen locker for Wayland.
  <https://github.com/swaywm/swaylock> || [swaylock](https://archlinux.org/packages/?name=swaylock)

- **swaylock-effects** — Swaylock, with fancy effects.
  <https://github.com/jirutka/swaylock-effects> || [swaylock-effects-git](https://aur.archlinux.org/packages/swaylock-effects-git/) (AUR)

- **tsscreenlock** — Screen locker used in theShell. Shows music controls, and if used with theShell, also shows desktop notifications.
  <https://github.com/vicr123/tsscreenlock> || [tsscreenlock](https://aur.archlinux.org/packages/tsscreenlock/) (AUR)

- **waylock** — Waylock is a screen locker for Wayland compositors implementing ext-session-lock-v1.
  <https://codeberg.org/ifreund/waylock> || [waylock](https://archlinux.org/packages/?name=waylock)

### Xorg

- **betterlockscreen** — *i3lock-color* wrapper. Betterlockscreen allows you to cache images with different filters and lockscreen with blazing speed.
  <https://github.com/betterlockscreen/betterlockscreen> || [betterlockscreen](https://aur.archlinux.org/packages/betterlockscreen/) (AUR)

- **Cinnamon Screensaver** — Screen locker for the Cinnamon desktop.
  <https://github.com/linuxmint/cinnamon-screensaver> || [cinnamon-screensaver](https://archlinux.org/packages/?name=cinnamon-screensaver)

- **Deepin Screensaver** — A lightweight Qt5 based screensaver.
  <https://github.com/linuxdeepin/deepin-screensaver> || [deepin-screensaver](https://archlinux.org/packages/?name=deepin-screensaver)

- **i3lock** — A simple screen locker. Provides user feedback and uses PAM authentication. The background can be set to an image or solid color.
  <https://i3wm.org/i3lock/> || [i3lock](https://archlinux.org/packages/?name=i3lock)

- **i3lock-blur** — Fork of *i3lock* which can use your desktop with the blur effect applied as a background.
  <https://github.com/karulont/i3lock-blur> || [i3lock-blur](https://aur.archlinux.org/packages/i3lock-blur/) (AUR)

- **i3lock-color** — Fork of *i3lock* with color and positioning configuration support and can use your desktop with the blur effect applied as a background.
  <https://github.com/Raymo111/i3lock-color> || [i3lock-color](https://aur.archlinux.org/packages/i3lock-color/) (AUR)

- **MATE Screensaver** — Screensaver and locker for MATE Desktop Environment.
  <https://github.com/mate-desktop/mate-screensaver> || [mate-screensaver](https://archlinux.org/packages/?name=mate-screensaver)

- **Light-locker** — A simple locker (forked from *gnome-screensaver*) that aims to have simple, sane, secure defaults and be well integrated with the desktop while not carrying any desktop-specific dependencies. It relies on [LightDM](../LightDM.md) for locking and unlocking your session via ConsoleKit/UPower or *logind/systemd*.
  <https://github.com/the-cavalry/light-locker> || [light-locker](https://archlinux.org/packages/?name=light-locker)

- **[slock](../Slock.md)** — Very simple and lightweight X screen locker. Offers only a black background when locked, there are no animations or text fields.
  <https://tools.suckless.org/slock/> || [slock](https://archlinux.org/packages/?name=slock)

- **sflock** — Simple screen locker utility for X, based on slock. Provides a very basic user feedback.
  <https://github.com/benruijl/sflock> || [sflock-git](https://aur.archlinux.org/packages/sflock-git/) (AUR)

- **xfce4-screensaver** — A screen saver and locker that aims to have simple, sane, secure defaults and be well integrated with the xfce desktop.
  <https://gitlab.xfce.org/apps/xfce4-screensaver> || [xfce4-screensaver](https://archlinux.org/packages/?name=xfce4-screensaver)

- **xlockmore** — Simple X11 screen lock with PAM support.
  <https://sillycycle.com/xlockmore.html> || [xlockmore](https://archlinux.org/packages/?name=xlockmore)

- **[XScreenSaver](../XScreenSaver.md)** — Screen saver and locker for the X Window System.
  <https://www.jwz.org/xscreensaver/> || [xscreensaver](https://archlinux.org/packages/?name=xscreensaver)

- **XSecureLock** — X11 screen lock utility designed with the primary goal of security.
  <https://github.com/google/xsecurelock> || [xsecurelock](https://archlinux.org/packages/?name=xsecurelock)

- **xtrlock** — Very lightweight X display locker. Keeps windows visible and displays lock icon instead of mouse cursor. Typing password followed by enter unlocks the screen.
  <https://packages.debian.org/sid/xtrlock> || [xtrlock](https://archlinux.org/packages/?name=xtrlock)

## Password auditing

- **Hashcat** — Multithreaded advanced password recovery utility.
  <https://hashcat.net/hashcat> || [hashcat](https://archlinux.org/packages/?name=hashcat)

- **[John the Ripper](https://en.wikipedia.org/wiki/John_the_Ripper)** — Password cracker.
  <https://www.openwall.com/john> || [john](https://archlinux.org/packages/?name=john)

- **zxcvbn** — Password strength estimator inspired by password crackers.
  <https://github.com/dropbox/zxcvbn> || Perl: [perl-data-password-zxcvbn](https://aur.archlinux.org/packages/perl-data-password-zxcvbn/) (AUR), Python: [python-zxcvbn](https://archlinux.org/packages/?name=python-zxcvbn)

## Password managers

> **Note:** Ensure that you understand the security model of a password manager before adopting one. Not all password managers protect against the same threat models.

### Console

- **[1Password](../1Password.md) CLI** — Proprietary tool for 1Password password manager.
  <https://1password.com/downloads/command-line/> || [1password-cli](https://aur.archlinux.org/packages/1password-cli/) (AUR)

- **Bitwarden** — Open source password manager with desktop, mobile, browser, and CLI versions. Cloud or self-hosted.
  <https://bitwarden.com/> || [bitwarden-cli](https://archlinux.org/packages/?name=bitwarden-cli)

- **gopass** — Advanced console based password manager, supporting GnuPG and other backends.
  <https://github.com/gopasspw/gopass> || [gopass](https://archlinux.org/packages/?name=gopass)

- **[Himitsu](../Himitsu.md)** — Secret storage manager.
  <https://himitsustore.org/> || [himitsu](https://aur.archlinux.org/packages/himitsu/) (AUR)

- **KeePassC** — Curses-based password manager compatible to KeePass v.1.x.
  <https://outerhaven.de/keepassc/> || [keepassc](https://aur.archlinux.org/packages/keepassc/) (AUR)

- **LastPass** — Hosted password manager.
  <https://www.lastpass.com/> || [lastpass-cli](https://aur.archlinux.org/packages/lastpass-cli/) (AUR)

- **[pass](../Pass.md)** — Simple console-based password manager featuring flat text file organization and GnuPG encryption. Support for OTP: [pass-otp](https://archlinux.org/packages/?name=pass-otp).
  <https://www.passwordstore.org/> || [pass](https://archlinux.org/packages/?name=pass)

- **passage** — A fork of password-store that uses age as backend.
  <https://github.com/FiloSottile/passage/> || [passage-git](https://aur.archlinux.org/packages/passage-git/) (AUR)

- **pwsafe** — Unix command-line program that manages encrypted password databases.
  <https://github.com/nsd20463/pwsafe> || [pwsafe](https://aur.archlinux.org/packages/pwsafe/) (AUR)

- **tpm** — Tiny password manager, inspired by pass, written entirely in POSIX shell.
  <https://github.com/nmeum/tpm> || [tpm](https://aur.archlinux.org/packages/tpm/) (AUR)

- **[Vault](../Vault.md)** — Proprietary tool for managing secrets.
  <https://developer.hashicorp.com/vault> || [vault](https://archlinux.org/packages/?name=vault)

- **kyp** — Local-first terminal password manager with TOTP support. Encrypted SQLite vault, Argon2id key derivation, AES-256-GCM encryption.
  <https://github.com/stickpro/kyp> || [kyp](https://aur.archlinux.org/packages/kyp/) (AUR)

### Graphical

- **[1Password](../1Password.md)** — Proprietary graphical user interface for 1Password password manager. Based on the [Electron](../Electron.md) platform.
  <https://support.1password.com/install-linux/#arch-linux> || [1password](https://aur.archlinux.org/packages/1password/) (AUR)

- **Authenticator** — Open source, two-factor authentication application built for GNOME.
  <https://apps.gnome.org/Authenticator/> || [authenticator](https://archlinux.org/packages/?name=authenticator)

- **Bitwarden** — Open source password manager with desktop, mobile, browser, and CLI versions. Cloud or self-hosted.
  <https://bitwarden.com/> || [bitwarden](https://archlinux.org/packages/?name=bitwarden)

- **ChiPass** — A password manager forked from KeePassXC 2.7.10 and ported to Qt 6.
  <https://chipass.org/> || [chipass](https://archlinux.org/packages/?name=chipass)

- **Ente Auth** — Open source 2FA authenticator, with end-to-end encrypted backups.
  <https://ente.com/auth/> || [ente-auth](https://aur.archlinux.org/packages/ente-auth/) (AUR)

- **Figaro's Password Manager 2** — GTK2 port of [Figaro's Password Manager](https://fpm.sourceforge.net/) with some new enhancements.
  <https://als.regnet.cz/fpm2/> || [fpm2](https://aur.archlinux.org/packages/fpm2/) (AUR)

- **Gabbro** — Password and passkey manager with YubiKey (FIDO2) support, using Argon2id and AES-256-GCM for quantum resistance. Local only.
  <https://github.com/gabbro-foss/gabbro> || [gabbro-bin](https://aur.archlinux.org/packages/gabbro-bin/) (AUR)

- **[KDE Wallet Manager](../KDE_Wallet.md)** — Tool to manage the passwords on your system. By using the KDE wallet subsystem, it not only allows you to keep your own secrets but also to access and manage the passwords of every application that integrates with the wallet. Part of [kde-utilities](https://archlinux.org/groups/x86_64/kde-utilities/).
  <https://userbase.kde.org/KDE_Wallet_Manager> || [kwalletmanager](https://archlinux.org/packages/?name=kwalletmanager)

- **[KeePass Password Safe](../KeePass.md)** — Mono-based password manager, which helps you to manage your passwords in a secure way.
  <https://keepass.info/> || [keepass](https://archlinux.org/packages/?name=keepass)

- **KeePassXC** — Community fork of KeePassX with more active development. Compatible with KeePass v.1.x (import only) and KeePass v.2.x.
  <https://keepassxc.org/> || [keepassxc](https://archlinux.org/packages/?name=keepassxc)

- **KeepSecret** — Password manager for viewing, editing, creating, or deleting passwords, suitable for both desktop and mobile platforms.
  <https://apps.kde.org/keepsecret/> || [keepsecret](https://archlinux.org/packages/?name=keepsecret)

- **Key Rack** — Password manager for GNOME to view and edit keys, like passwords or tokens, stored by apps.
  <https://gitlab.gnome.org/World/key-rack> || [key-rack](https://archlinux.org/packages/?name=key-rack)

- **Keysmith** — OTP generation software by KDE. Part of [kde-utilities](https://archlinux.org/groups/x86_64/kde-utilities/).
  <https://apps.kde.org/keysmith/> || [keysmith](https://archlinux.org/packages/?name=keysmith)

- **OTPClient** — Highly secure and easy to use GTK software for two-factor authentication that supports both Time-based One-time Passwords (TOTP) and HMAC-Based One-Time Passwords (HOTP).
  <https://github.com/paolostivanin/OTPClient> || [otpclient](https://aur.archlinux.org/packages/otpclient/) (AUR)

- **Passbook** — Modern password manager for GNOME.
  <https://wiki.gnome.org/Apps/Passbook> || [passbook](https://aur.archlinux.org/packages/passbook/) (AUR)

- **Password Safe** — Simple and secure password manager.
  <https://pwsafe.org/> || [passwordsafe](https://aur.archlinux.org/packages/passwordsafe/) (AUR)

- **Proton Pass** — European-hosted password manager.
  <https://proton.me/pass> || [proton-pass](https://aur.archlinux.org/packages/proton-pass/) (AUR)

- **QtPass** — GUI for pass, the standard unix password manager.
  <https://qtpass.org/> || [qtpass](https://archlinux.org/packages/?name=qtpass)

- **Revelation** — Password manager for the GNOME desktop.
  <https://revelation.olasagasti.info/> || [revelation](https://aur.archlinux.org/packages/revelation/) (AUR)

- **[Seahorse](https://en.wikipedia.org/wiki/Seahorse_%28software%29)** — GNOME application for managing encryption keys and passwords in the GNOME Keyring. Part of [gnome-extra](https://archlinux.org/groups/x86_64/gnome-extra/).
  <https://wiki.gnome.org/Apps/Seahorse> || [seahorse](https://archlinux.org/packages/?name=seahorse)

- **Secrets** — Password manager for GNOME which makes use of the KeePass v.4 format.
  <https://apps.gnome.org/Secrets/> || [secrets](https://archlinux.org/packages/?name=secrets)

## Cryptography

### Hash checkers

- **cfv** — Tiny utility to both test and create checksum files, support *.sfv*, *.csv*, *.crc*, *.md5*, *md5sum*, *sha1sum*, *.torrent*, *par*, and *.par2* files.
  <https://cfv.sourceforge.net/> || [cfv](https://aur.archlinux.org/packages/cfv/) (AUR)

- **Collision** — GUI tool to generate, compare and verify MD5, SHA-1, SHA-256, SHA-512, Blake3, CRC32 and Adler32 hashes.
  <https://apps.gnome.org/Collision/> || [collision](https://archlinux.org/packages/?name=collision)

- **GtkHash** — A GTK utility for computing message digests or checksums.
  <https://gtkhash.org/> || [gtkhash](https://aur.archlinux.org/packages/gtkhash/) (AUR)

- **hashdeep** — A cross-platform tools to compute hashes, or message digests, for any number of files.
  <https://md5deep.sourceforge.net/> || [hashdeep](https://aur.archlinux.org/packages/hashdeep/) (AUR)

- **Hash-o-matic** — Simple hash validator allowing to compare two files, generate the checksum of a file and verify if a hash matches a file.
  <https://apps.kde.org/hashomatic/> || [hash-o-matic](https://archlinux.org/packages/?name=hash-o-matic)

- **MassHash** — A set of file hashing tools (both CLI and GTK GUI) written in Python. Supported algorithms include MD5, SHA-1, SHA-224, SHA-256, SHA-384, SHA-512.
  <https://jdleicher.github.io/MassHash/> || [masshash](https://aur.archlinux.org/packages/masshash/) (AUR)

- **Parchive** — Utility which creates and uses PAR2 files to detect damage in data files and repair them if necessary.
  <https://github.com/Parchive/par2cmdline> || [par2cmdline](https://archlinux.org/packages/?name=par2cmdline)

- **Quick Hash GUI** — A GUI to enable the rapid selection and subsequent hashing of files (individually or recursively throughout a folder structure) text and (on Linux) disks.
  <https://www.quickhash-gui.org/> || [quickhash-gui-bin](https://aur.archlinux.org/packages/quickhash-gui-bin/) (AUR)

- **RHash** — Utility for verifying hash sums (SFV, CRC, etc). Supports lots of algorithms.
  <https://github.com/rhash/RHash/> || [rhash](https://archlinux.org/packages/?name=rhash)

### Encryption, signing, steganography

- **age** — A simple, modern and secure encryption tool (and library) with small explicit keys, no config options, and UNIX-style composability.
  <https://age-encryption.org/v1> || Go: [age](https://archlinux.org/packages/?name=age), Rust: [rage-encryption](https://archlinux.org/packages/?name=rage-encryption)

- **ccrypt** — A command-line utility for encrypting and decrypting files and streams based on [Rijndael](https://en.wikipedia.org/wiki/Advanced_Encryption_Standard).
  <https://ccrypt.sourceforge.net/> || [ccrypt](https://aur.archlinux.org/packages/ccrypt/) (AUR)

- **[GnuPG](../GnuPG.md)** — The GNU project's complete and free implementation of the OpenPGP standard as defined by RFC4880. Free and Open Source replacement of PGP, mostly used for digital signing of packages.
  <https://gnupg.org/> || [gnupg](https://archlinux.org/packages/?name=gnupg)

- **GPG-Crypter** — Graphical front-end to GnuPG (GPG) using the GTK3 toolkit and GPGME library.
  <https://sourceforge.net/projects/gpg-crypter/> || [gpg-crypter](https://aur.archlinux.org/packages/gpg-crypter/) (AUR)

- **GpgFrontend** — GUI for OpenPGP. It makes encryption, signing, and key management easier and more trustworthy in everyday privacy workflows.
  <https://gpgfrontend.bktus.com/> || [gpgfrontend](https://aur.archlinux.org/packages/gpgfrontend/) (AUR)

- **[KeePassXC](../KeePass.md)** — Mainly used for password management and generation, but also supports attaching arbitrary files to entries in an encrypted database.
  <https://keepassxc.org> || [keepassxc](https://archlinux.org/packages/?name=keepassxc)

- **[Keybase](../Keybase.md)** — Key directory mapping social media identities, with cross platform encrypted chat, cloud storage, and git repositories.
  <https://keybase.io/> || [keybase](https://aur.archlinux.org/packages/keybase/) (AUR)

- **Keyoxide ASPE CLI** — Ariadne Signature Profile Exchange (ASPE) CLI for identity profile platforms like Keyoxide.
  <https://codeberg.org/keyoxide/kx-aspe-cli> || [kx-aspe-git](https://aur.archlinux.org/packages/kx-aspe-git/) (AUR)

- **Keysign** — GTK application to use GnuPG for signing other people's keys. Quickly, easily, and securely.
  <https://wiki.gnome.org/Apps/Keysign> || [gnome-keysign](https://archlinux.org/packages/?name=gnome-keysign)

- **[KGpg](https://en.wikipedia.org/wiki/KGPG)** — Simple interface for GnuPG, for KDE. Part of [kde-utilities](https://archlinux.org/groups/x86_64/kde-utilities/).
  <https://apps.kde.org/kgpg/> || [kgpg](https://archlinux.org/packages/?name=kgpg)

- **Kleopatra** — Certificate Manager and Unified Crypto GUI for KDE. It supports managing X.509 and OpenPGP certificates in the GpgSM keybox and retrieving certificates from LDAP servers. Part of [kde-pim](https://archlinux.org/groups/x86_64/kde-pim/).
  <https://apps.kde.org/kleopatra/> || [kleopatra](https://archlinux.org/packages/?name=kleopatra)

- **Lock** — Graphical frontend for GnuPG making use of a beautiful LibAdwaita GUI.
  <https://konstantintutsch.com/Lock/> || [lock](https://aur.archlinux.org/packages/lock/) (AUR)

- **minisign** — Simple program that only implements key signing.
  <https://github.com/jedisct1/minisign> || [minisign](https://archlinux.org/packages/?name=minisign)

- **[OpenSSH](../OpenSSH.md)** — De facto SSH implementation that supports message signing.
  <https://github.com/openssh/openssh-portable/blob/master/PROTOCOL.sshsig> || [openssh](https://archlinux.org/packages/?name=openssh)

- **[opgpcard](../OpenPGP-card-tools.md)** — CLI tool to inspect, manage and use OpenPGP cards.
  <https://codeberg.org/openpgp-card/openpgp-card-tools> || [openpgp-card-tools](https://archlinux.org/packages/?name=openpgp-card-tools)

- **passphrase2pgp** — Reproducibly generate private key in OpenPGP/OpenSSH formats according to user input passphrase and optionally sign message in one go.
  <https://github.com/skeeto/passphrase2pgp> || [passphrase2pgp](https://aur.archlinux.org/packages/passphrase2pgp/) (AUR)

- **rsop** — [Stateless OpenPGP](../Stateless_OpenPGP.md) (SOP) based on rpgp.
  <https://codeberg.org/heiko/rsop> || [rsop](https://archlinux.org/packages/?name=rsop)

- **[Seahorse](https://en.wikipedia.org/wiki/Seahorse_%28software%29)** — GNOME application for managing encryption keys and passwords in the GNOME Keyring. Part of [gnome-extra](https://archlinux.org/groups/x86_64/gnome-extra/).
  <https://wiki.gnome.org/Apps/Seahorse> || [seahorse](https://archlinux.org/packages/?name=seahorse)

- **scrypt** — Command-line encryption utility featuring the memory-hardened `scrypt` key derivation function.
  <https://www.tarsnap.com/scrypt.html> || [scrypt](https://archlinux.org/packages/?name=scrypt)

- **shig** — CLI utility to create and verify signatures in [ssh-keygen(1) § Y](https://man.archlinux.org/man/ssh-keygen.1#Y) compatible format.
  <https://github.com/SierraSoftworks/shig> || [shig-git](https://aur.archlinux.org/packages/shig-git/) (AUR)

- **[sq](../Sequoia_PGP.md)** — A command-line frontend for Sequoia, an implementation of OpenPGP.
  <https://sequoia-pgp.org/> || [sequoia-sq](https://archlinux.org/packages/?name=sequoia-sq)

- **sqop** — Implementation of the [Stateless OpenPGP](../Stateless_OpenPGP.md) Interface using Sequoia.
  <https://sequoia-pgp.org/> || [sequoia-sop](https://archlinux.org/packages/?name=sequoia-sop)

- **stegcloak** — CLI steganography tool to hide encrypted messages in plain text using invisible characters and passwords.
  <https://github.com/KuroLabs/stegcloak> || [nodejs-stegcloak](https://aur.archlinux.org/packages/nodejs-stegcloak/) (AUR)

- **steghide** — A steganography utility that is able to hide data in various kinds of image and audio files.
  <https://steghide.sourceforge.net> || [steghide](https://aur.archlinux.org/packages/steghide/) (AUR)

### Data-at-rest encryption

See [Data-at-rest encryption](../Data-at-rest_encryption.md).

### Password hashing

- **[Argon2](https://en.wikipedia.org/wiki/Argon2)** — [Key derivation function (KDF)](https://en.wikipedia.org/wiki/Key_derivation_function) for secure password hashing, resistant to brute-force and side-channel attacks.
  <https://github.com/P-H-C/phc-winner-argon2> || C: [argon2](https://archlinux.org/packages/?name=argon2), Perl: [perl-crypt-argon2](https://aur.archlinux.org/packages/perl-crypt-argon2/) (AUR), Python: [python-argon2-cffi](https://archlinux.org/packages/?name=python-argon2-cffi)

## Privilege elevation

- **[doas](../Doas.md)** — A portable version of OpenBSD's *doas* command, known for being substantially smaller in size compared to sudo while pursuing the same goal of running commands [as root or another user](../Doas.md#usage).
  <https://github.com/Duncaen/OpenDoas> || [opendoas](https://archlinux.org/packages/?name=opendoas)

- **[pkexec(1)](https://man.archlinux.org/man/pkexec.1)** — A [Polkit](../Polkit.md) application that allows an authorized user to run commands or an interactive shell as another user. Configured using Polkit rules.
  <https://gitlab.freedesktop.org/polkit/polkit/> || [polkit](https://archlinux.org/packages/?name=polkit)

- **[run0](../Systemd/run0.md)** — An alternative invocation of [systemd-run(1)](https://man.archlinux.org/man/systemd-run.1) to temporarily and interactively acquire elevated or different privileges. Does not rely on SetUID and SetGID. Uses Polkit for authentication.
  <https://systemd.io/> || [systemd](https://archlinux.org/packages/?name=systemd)

- **[su](../Su.md)** — Command used to assume the identity of [another user](../Su.md#usage) on the system.
  <https://git.kernel.org/pub/scm/utils/util-linux/util-linux.git/about/> || [util-linux](https://archlinux.org/packages/?name=util-linux)

- **[sudo](../Sudo.md)** — Command to delegate the ability to run commands [as root or another user](../Sudo.md#usage) while providing an audit trail.
  <https://www.sudo.ws/sudo/> || [sudo](https://archlinux.org/packages/?name=sudo)

- **sudo-rs** — A memory safe implementation of sudo and su.
  <https://github.com/trifectatechfoundation/sudo-rs> || [sudo-rs](https://archlinux.org/packages/?name=sudo-rs)
