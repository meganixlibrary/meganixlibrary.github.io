---
title: "Synchronization and backup programs"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Synchronization_and_backup_programs"
license: "GFDL-1.3-or-later"
aliases: ["Backup program", "Backup programs", "Synchronization program"]
categories: ["Synchronization", "Backup", "Software comparisons"]
revision: 863150
updated: "2026-01-29"
---

# Synchronization and backup programs

**Related articles**

- [System backup](System_backup.md)
- [Disk cloning](Disk_cloning.md)
- [List of applications/Internet#File sharing](List_of_applications/Internet/file-sharing.md)
- [System maintenance#Backup](System_maintenance.md#backup)
- [Dotfiles](Dotfiles.md)
- [File recovery](File_recovery.md)

This page lists and compares applications that synchronize data between two or more locations, and those that build on top of such functionality to make incremental copies of important data for backup purposes. Because of their relationship, the two groups share several traits that justify describing them in the same article.

## Important considerations

In order to choose the best program for one's own needs, the following aspects should be considered:

- The type of backup medium that is going to store the data, e.g. CD, DVD, remote server, external hard drive, etc.
- The planned frequency of backups, e.g. daily, weekly, monthly, etc.
- The features expected from the backup solution, e.g. compression, encryption, handles renames, etc.
- The planned method to restore backups if needed.

## Data synchronization

These applications simply keep directories synchronized between multiple locations/machines, in a "mirror" fashion. Nonetheless, most of them still allow storing and reverting to old revisions of modified or deleted files.

See also:

- [List of applications/Utilities#File synchronization and backup](List_of_applications/Utilities/files.md#file-synchronization-and-backup)
- [List of applications/Internet#Cloud synchronization clients](List_of_applications/Internet/file-sharing.md#cloud-synchronization-clients)
- [Wikipedia:Comparison of file synchronization software](https://en.wikipedia.org/wiki/Comparison_of_file_synchronization_software)

### Legend

- **Name**: The application name, linking to the ArchWiki article or the official website.
- **Package**: A link to the package.
- **Implementation**: The programming language, library, or utility that the application is based on.
- **Delta transfer**: Only the modified *parts* of files are transferred.
- **Encrypted transfer**: Data is encrypted by default when transferred over the network.
- **FS metadata**: File system permissions and attributes are synchronized.
- **Resumable**: The synchronization can be resumed if interrupted.
- **Handles renames**: Moved/renamed files are detected and not stored or transferred twice. It typically means that a checksum of files or its chunks is computed. Applications missing this functionality can be supplemented by combining with [hsync](https://aur.archlinux.org/packages/hsync/) (AUR), which *only* synchronizes renames.
- **Version control**: The old version of files are backed up (*reverse incremental backup*).
- **Change propagation**

  Specifies in how many directions changes can be propagated.
  - *unidirectional* means one-way synchronization of two locations,
  - *bidirectional* means two-way synchronization of two locations and
  - *multidirectional* means full synchronization of more than two locations.

- **Conflict resolution**: The application handles file conflicts, either automatically or interactively, i.e. it does not silently discard conflicting files. This attribute does not apply to applications that only propagate changes in one direction.
- **FS monitoring**: The application listens to file system events to trigger the synchronization.
- **CLI**: The application provides a command-line interface.
- **Other interfaces**: The application has the specified user interfaces, e.g. GUI, TUI, or web-based.
- **License**: The license of the server and client applications.
- **Other platforms**: Supported operating systems other than Linux.
- **Maintained**: The project is maintained.
- **Specificity**: Brief notes about special features that notably set the application apart from the others.

### Table

> **This article or section needs expansion.** **Reason:** Fill in the blanks. (Discuss in [Talk:Synchronization and backup programs](https://wiki.archlinux.org/title/Talk:Synchronization_and_backup_programs))

| Name | Package | Implementation | Delta transfer | Encrypted transfer | FS metadata | Resumable | Handles renames | Version control | Change propagation | Conflict resolution | FS monitoring | CLI | Other interfaces | License | Other platforms | Maintained | Specificity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **[FreeFileSync](https://www.freefilesync.org/)** | [freefilesync-bin](https://aur.archlinux.org/packages/freefilesync-bin/) (AUR) | C++ | No [\[1\]](https://freefilesync.org/forum/viewtopic.php?t=1828) | SFTP [\[2\]](https://www.freefilesync.org/faq.php#features) | Yes [\[3\]](https://freefilesync.org/forum/viewtopic.php?t=5122#p17587) | ? | Yes [\[4\]](https://www.freefilesync.org/faq.php#features) | Yes [\[5\]](https://www.freefilesync.org/manual.php?topic=versioning) | **uni**directional / **multi**directional | interactive | Yes [\[6\]](https://freefilesync.org/manual.php?topic=realtimesync) | No | Yes | GPLv3 | Windows, macOS | Yes |  |
| **[git-annex](https://git-annex.branchable.com/)** | [git-annex](https://archlinux.org/packages/?name=git-annex) | Haskell, git | rsync [\[7\]](https://git-annex.branchable.com/transferring_data/) | rsync, others [\[8\]](https://git-annex.branchable.com/transferring_data/) | No, but has custom non-FS metadata [\[9\]](https://git-annex.branchable.com/metadata/) | Yes [\[10\]](https://git-annex.branchable.com/transferring_data/) | Yes, content-addressable storage | Yes | **multi**directional; with git remotes [\[11\]](https://git-annex.branchable.com/sync/) | renames conflicting files [\[12\]](https://git-annex.branchable.com/automatic_conflict_resolution/) | optional, git-annex assistant | Yes | [git-annex assistant](https://git-annex.branchable.com/assistant/) | GPLv3 | FreeBSD, macOS, Android (via Termux), Windows (beta) | Yes | Manage files with git |
| **[osync.sh](https://github.com/deajan/osync)** | [osync](https://aur.archlinux.org/packages/osync/) (AUR) | Bash, based on rsync | rsync | rsync | Yes | Yes | No | Yes | **bi**directional | keeps multiple versions of a file [\[13\]](http://www.netpower.fr/sites/default/files/soft/html-doc/osync_v1.2.html#toc-Subsubsection-1.3.1) \[[dead link](https://en.wikipedia.org/wiki/Wikipedia:Link_rot) 2025-11-17—SSL error\] | optional [\[14\]](https://github.com/deajan/osync#daemon-mode) | Yes | No | BSD | FreeBSD, Windows (via WSL, MSYS, Cygwin), macOS, Android (via Termux), QTS, pfSense | Yes |  |
| **[rclone](https://rclone.org/)** | [rclone](https://archlinux.org/packages/?name=rclone) | Go | No [\[15\]](https://rclone.org/faq/#why-doesn-t-rclone-support-partial-transfers-binary-diffs-like-rsync) | Yes [\[16\]](https://rclone.org/crypt/) | Yes [\[17\]](https://rclone.org/docs/#metadata) | No [\[18\]](https://github.com/rclone/rclone/issues/87) | Yes [\[19\]](https://rclone.org/docs/#track-renames) | Yes [\[20\]](https://rclone.org/commands/rclone_sync/#sync-options) | **uni**directional / **bi**directional [\[21\]](https://rclone.org/faq/#can-rclone-do-bi-directional-sync) | interactive, renames, or deletes conflicting files [\[22\]](https://rclone.org/commands/rclone_bisync/#options) | No [\[23\]](https://github.com/rclone/rclone/issues/249) | Yes | [Web (experimental)](https://rclone.org/gui/) | MIT | FreeBSD, Windows, macOS, Plan9, Solaris | Yes | Optimized for synchronization with cloud storage, behavior varies with the features supported by the remote location. |
| **[rdiff-backup](https://rdiff-backup.net/)** | [rdiff-backup](https://aur.archlinux.org/packages/rdiff-backup/) (AUR) | Python, librsync | rsync | rsync | Yes | No | No | Yes | **uni**directional |  | No | Yes | No | GPLv2 | FreeBSD, Windows, macOS | Yes |  |
| **[Resilio Sync](Resilio_Sync.md)** | [rslsync](https://aur.archlinux.org/packages/rslsync/) (AUR) | C++ | Yes | Yes | partial [\[24\]](https://platform.resilio.com/hc/en-us/articles/360006551279-File-properties-being-synchronized-and-not) | Yes | Yes [\[25\]](https://help.resilio.com/hc/en-us/articles/209606526-What-happens-when-file-is-renamed) | Yes | **multi**directional | renames conflicting files [\[26\]](https://help.resilio.com/hc/en-us/articles/204753629-Conflict-files-in-Sync) | Yes [\[27\]](https://platform.resilio.com/hc/en-us/articles/360015609859-How-agents-detect-file-changes) | No | Web | Proprietary freemium | As for v3: Windows, macOS, Android, iOS | Yes | P2P sync |
| **[rsync](Rsync.md)** | [rsync](https://archlinux.org/packages/?name=rsync) | C | Yes | SSH or native protocol | Yes | Yes | No | - `--link-dest` with hard links [\[28\]](https://www.ibm.com/developerworks/aix/library/au-spunix_rsync/index.html#backup)<br>- `--backup` | **uni**directional |  | No | Yes | [Rsync#Front-ends](Rsync.md#front-ends) | GPLv3 | FreeBSD, Windows (via WSL, MSYS, Cygwin), macOS, Android (via Termux) | Yes | Standard tool available on all Linux distributions. |
| **[SparkleShare](https://www.sparkleshare.org/)** | [sparkleshare](https://aur.archlinux.org/packages/sparkleshare/) (AUR) | C#, git | Yes | AES-256 [\[29\]](https://github.com/hbons/SparkleShare/wiki/Client-Side-Encryption) | ? | ? | Yes | Yes | ? | ? | ? | No | Yes | GPLv3 | Windows, macOS | No [\[30\]](https://github.com/hbons/SparkleShare/issues/2006) | It can sync with any Git server over SSH. |
| **[Syncany](https://www.syncany.org/)** | [syncany](https://aur.archlinux.org/packages/syncany/) (AUR) | Java | ? | ? | ? | ? | ? | ? | ? | ? | ? | Yes | Yes | GPLv3 | Windows, macOS, Docker | No [\[31\]](https://github.com/syncany/syncany/graphs/contributors) |  |
| **[Syncthing](Syncthing.md)** | [syncthing](https://archlinux.org/packages/?name=syncthing) | Go | Yes [\[32\]](https://docs.syncthing.net/users/faq.html#is-synchronization-fast) | Yes [\[33\]](https://docs.syncthing.net/users/security.html) | partial [\[34\]](https://docs.syncthing.net/users/faq.html#what-things-are-synced) | Yes | Yes, but it has issues with multiple and/or big files renames [\[35\]](https://forum.syncthing.net/t/renaming-files-and-folders/23836/30) | Yes [\[36\]](https://docs.syncthing.net/users/versioning.html), previous versions moved to archive folder | **multi**directional | renames conflicting files [\[37\]](https://docs.syncthing.net/users/faq.html#what-if-there-is-a-conflict) | Yes | Yes | Web, GTK | MPL v2 | BSD, Windows, macOS, Android (fork), Dragonfly, Illumos, Solaris | Yes | P2P sync |
| **[Synkron](https://synkron.sourceforge.net/)** | [synkron](https://aur.archlinux.org/packages/synkron/) (AUR) | C++ | ? | ? | ? | ? | ? | ? | **multi**directional | ? | ? | No | Qt | GPLv2 | BSD, Windows, macOS, ChromeOS | No [\[38\]](https://sourceforge.net/projects/synkron/) |  |
| **[taskd](Taskd.md)** | [taskd-git](https://aur.archlinux.org/packages/taskd-git/) (AUR) | C++, Python | Yes | Yes | ? | Yes | ? | ? | **multi**directional | ? | No | Yes | No | MIT | Android | No |  |
| **[Unison](Unison.md)** | [unison](https://archlinux.org/packages/?name=unison) | OCaml | Yes | Yes | partial [\[39\]](https://github.com/bcpierce00/unison/blob/master/doc/unison-manual.tex#L2050) (Subsection "perms") | optional [\[40\]](https://github.com/bcpierce00/unison/blob/master/doc/unison-manual.tex#L2266) (Subsection "speeding") | No - "Unison sees the rename as a delete and a separate create" [\[41\]](https://github.com/bcpierce00/unison/blob/master/doc/unison-manual.tex#L1130) (Subsection "caveats") | Yes [\[42\]](https://github.com/bcpierce00/unison/blob/master/doc/unison-manual.tex#L1515) (Subsection "backups") | **bi**directional | interactive | Yes, built-in for Linux and Windows since before version 2.48: [\[43\]](https://github.com/bcpierce00/unison/blob/master/NEWS.md#changes-in-248) For macOS see "unison-fsmonitor": [\[44\]](https://github.com/autozimu/unison-fsmonitor) | Yes | GTK2 | GPLv3 | FreeBSD, Windows, macOS | Yes [\[45\]](https://github.com/bcpierce00/unison/blob/master/NEWS.md) |  |
| **[yarsync](https://github.com/ynikitenko/yarsync)** | [yarsync](https://aur.archlinux.org/packages/yarsync/) (AUR) | Python, based on rsync | rsync | rsync | Yes | Yes | Yes | Yes, for repository snapshots (each file has a single version) | **uni**directional / **multi**directional | renames one file | No | Yes | No | GPLv3 | Windows (via WSL, MSYS, Cygwin), macOS, Android (via Termux) | Yes | UNIX-like systems or backup drives, CLI like *git*. |
| **[Zaloha2.sh](https://github.com/Fitus/Zaloha2.sh)** |  | bash | No | SSH+SCP | optional | No | No | No | **bi**directional | interactive | No | Yes | No | MIT | BSD, Windows (via WSL, MSYS, Cygwin), macOS, Android (via Termux) | Yes [\[46\]](https://github.com/Fitus/Zaloha2.sh) | Small and simple |

## Incremental backups

Applications that can do [incremental backups](https://en.wikipedia.org/wiki/Incremental_backup) remember and take into account what data has been backed up during the last run (so-called "diffs") and eliminate the need to have duplicates of unchanged data. Restoring the data to a certain point in time would require locating the last full backup and all the incremental backups from then to the moment when it is supposed to be restored. This sort of backup is useful for those who do it very often.

See also:

- [Wikipedia:List of backup software](https://en.wikipedia.org/wiki/List_of_backup_software)
- [Wikipedia:Comparison of backup software](https://en.wikipedia.org/wiki/Comparison_of_backup_software)
- [Wikipedia:Comparison of online backup services](https://en.wikipedia.org/wiki/Comparison_of_online_backup_services)

**Legend:**

- **Name**: the application name, linking to the ArchWiki article or the official website.
- **Package**: a link to the package.
- **Implementation**: the programming language, library, or utility that the application is based on.
- **Compressed storage**: compression is used for storage.
- **Encrypted storage**: encryption is used for storage.
- **Delta transfer**: only the modified *parts* of files are transferred.
- **Encrypted transfer**: data is encrypted by default when transferred over a network.
- **FS metadata**: file system permissions and attributes are backed up.
- **Easy access**: the backup is stored plainly in the file system, or is mountable as such.
- **Resumable**: the backup can be resumed without restarting it if interrupted.
- **Multithreading**: the backup can be done in multiple threads of execution concurrently.
- **Handles renames**: moved/renamed files are detected and not stored or transferred twice; it typically means that a checksum is computed for files or chunks thereof.
- **CLI**: the application is command-line driven, i.e. it is scriptable.
- **Other interfaces**: the application has the specified user interfaces, e.g. GUI, TUI, or web-based.
- **Licence**: the licence of the server and client applications.
- **Other platforms**: supported operating systems other than Linux.
- **Maintained**: whether the project is maintained.
- **Deduplication**: whether the program supports deduplicating saved files
- **Specificity**: brief notes about special features that notably set the application apart from the others.

### Single machine

These applications are aimed at backing up data from the machine they are installed on, although the backup destination can be located on an external machine or storage media.

#### Chunk-based increments

> **This article or section needs expansion.** **Reason:** Fill in the blanks. *FS metadata* column: What does *Immature* mean? *Resumable* column: What does *Pausing only* / *Kinda through tar* mean? (Discuss in [Talk:Synchronization and backup programs](https://wiki.archlinux.org/title/Talk:Synchronization_and_backup_programs))

If a file is modified, these applications store only its changed *parts* at the next snapshot. Compared to [#File-based increments](Synchronization_and_backup_programs.md#file-based-increments) applications, these are more space-efficient, especially when large files receive small modifications; on the other hand, the archived snapshots have to be opened with the backup application that created them, since the files have to be reconstructed from the stored binary diffs.

| Name | Package | Implementation | Compressed storage | Encrypted storage | Delta transfer | Encrypted transfer | FS metadata | Easy access | Resumable | Multithreading | Handles renames | CLI | Other interfaces | Licence | Other platforms | Maintained | Deduplication | Specificity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **[Areca Backup](https://areca.sourceforge.net/)** | [areca](https://aur.archlinux.org/packages/areca/) (AUR) | Java | Zip, Zip64 | AES128, AES256 | Yes | Yes | Yes | No | Pausing only | No [\[47\]](https://sourceforge.net/p/areca/discussion/587586/thread/cffda80a/) | No | Yes | Yes | GPLv2 | Windows | No |  |  |
| **[Borg backup](Borg_backup.md)** | [borg](https://archlinux.org/packages/?name=borg) | Python, C (Cython) | lz4, zlib, lzma, zstd | AES256 | Yes | SSH | Yes [\[48\]](https://borgbackup.readthedocs.org/en/stable/faq.html#which-file-types-attributes-etc-are-preserved) | Yes [\[49\]](https://borgbackup.readthedocs.org/en/stable/usage.html#borg-mount) | Yes [\[50\]](https://borgbackup.readthedocs.org/en/stable/faq.html#if-a-backup-stops-mid-way-does-the-already-backed-up-data-stay-there) | No [\[51\]](https://github.com/borgbackup/borg/issues/37) | Yes | Yes | third party | BSD | \*BSD, macOS, Windows (Cygwin / WSL)[\[52\]](https://borgbackup.readthedocs.io/en/stable/#main-features) | Yes | Yes, based on variable length chunks. | Support both local and SSH-based remote backup destination. |
| **[bup](https://bup.github.io/)** | [bup](https://archlinux.org/packages/?name=bup) | C, Python, git | Yes | No | Yes | Yes | Immature | Yes [\[53\]](https://bup.github.io/man/bup-fuse.1.html) | pick up where you left off [\[54\]](https://github.com/bup/bup/blob/master/README.md#reasons-bup-is-awesome) | No | Yes | Yes | [thesafe](https://aur.archlinux.org/packages/thesafe/) (AUR) | GPLv2 | NetBSD, Windows, macOS | Yes | Yes | Same storage format as git. |
| **[Duplicacy](https://duplicacy.com/)** | [duplicacy](https://aur.archlinux.org/packages/duplicacy/) (AUR) | Go | Yes | Yes | Yes | Yes | Yes | Yes [\[55\]](https://github.com/gilbertchen/duplicacy/wiki/Storage-Backends) | Yes [\[56\]](https://forum.duplicacy.com/t/is-backup-pause-resume-supported/351/3) | Yes [\[57\]](https://github.com/gilbertchen/duplicacy/wiki/backup#-threads-n) | Yes [\[58\]](https://github.com/gilbertchen/duplicacy/wiki/Lock-Free-Deduplication#two-step-fossil-collection) | Yes | [duplicacy-web](https://aur.archlinux.org/packages/duplicacy-web/) (AUR) | [Custom (non-free)](https://github.com/gilbertchen/duplicacy/blob/master/LICENSE.md) | FreeBSD, macOS, Windows | Yes | Yes |  |
| **[Duplicati](https://www.duplicati.com/)** | [duplicati-canary-bin](https://aur.archlinux.org/packages/duplicati-canary-bin/) (AUR) | C# | Yes | Yes | Yes | Yes | Yes | No | Pausing only | Yes [\[59\]](https://github.com/duplicati/duplicati/issues/3174#issuecomment-546057181) | No | Yes | Yes | MIT | Windows, macOS | Yes | Yes |  |
| **[Duplicity](Duplicity.md)** | [duplicity](https://archlinux.org/packages/?name=duplicity) | librsync | gzip | gpg | Yes | Yes | ? | No | Yes | No | No | Yes | [Yes](Duplicity.md#front-ends) | GPLv2 |  | Yes |  |  |
| **[Kopia](https://kopia.io)** | [kopia](https://aur.archlinux.org/packages/kopia/) (AUR) | Go, Javascript front-end | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Apache 2.0 | Windows, macOS, OpenBSD | Yes | Yes |  |
| **[Kup Backup System](https://apps.kde.org/kup/)** | [kup](https://archlinux.org/packages/?name=kup) | rsync, bup front-end | Yes | Yes | Yes | Yes | Immature | Yes | No | ? | Yes | bup | Qt | GPLv2 |  | Yes |  |  |
| **[Restic](Restic.md)** | [restic](https://archlinux.org/packages/?name=restic) | Go | Yes | Mandatory ([AES-256](https://github.com/restic/restic/blob/master/doc/design.rst#keys-encryption-and-mac)) | Yes | Yes | Yes [\[60\]](https://restic.readthedocs.io/en/latest/manual_rest.html#metadata-handling) | Yes [\[61\]](https://restic.readthedocs.io/en/stable/050_restore.html#restore-using-mount) | Yes [\[62\]](https://github.com/restic/restic/pull/310) | Yes [\[63\]](https://forum.restic.net/t/multithreaded-backup/3062/3) | Yes | Yes | No [\[64\]](https://github.com/restic/restic/issues/60) | BSD | OpenBSD, Windows, macOS | Yes | Yes [\[65\]](https://restic.readthedocs.io/en/v0.3.3/Design/#backups-and-deduplication) | Supports storage on various cloud services natively and through [rclone](https://archlinux.org/packages/?name=rclone). |
| **[ZBackup](http://zbackup.org/)** | [zbackup](https://aur.archlinux.org/packages/zbackup/) (AUR) | C++ | LZMA, LZO | AES | Yes | Yes | ? | No | No | ? | Kinda through tar | Yes | No | GPLv2 |  | No | Yes | Repository consists of immutable files. |

#### File-based increments

> **This article or section needs expansion.** **Reason:** Fill in the blanks. (Discuss in [Talk:Synchronization and backup programs](https://wiki.archlinux.org/title/Talk:Synchronization_and_backup_programs))

If a file is modified, these applications store its new version entirely at the next snapshot. Compared to [#Chunk-based increments](Synchronization_and_backup_programs.md#chunk-based-increments) applications, these are less space-efficient, especially when large files receive small modifications; on the other hand, often the archived snapshots can be opened without the need to have the backup application installed.

**Specific legend:**

- **Hard links**: whether unmodified files are stored as hard links to previous versions.

| Name | Package | Implementation | Compressed storage | Encrypted storage | Delta transfer | Encrypted transfer | FS metadata | Easy access | Resumable | Handles renames | Hard links | CLI | Other interfaces | Licence | Other platforms | Maintained | Specificity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **[Back In Time](Back_In_Time.md)** | [backintime](https://aur.archlinux.org/packages/backintime/) (AUR) | Python, rsync, diff | No | Yes | rsync | rsync | rsync | Yes | No | No | Yes [\[66\]](https://backintime.readthedocs.io/en/latest/) | Yes | Qt | GPLv2 |  | Yes |  |
| **[DAR](http://dar.linux.free.fr/) (Disk ARchive)** | [dar](https://aur.archlinux.org/packages/dar/) (AUR) | C++ | special archive format | Yes | Yes | Yes | ? | ? | ? | ? | No [\[67\]](http://dar.linux.free.fr/doc/Features.html) | Yes | [dargui](https://aur.archlinux.org/packages/dargui/) (AUR) | GPLv2 | FreeBSD, NetBSD, Windows, macOS | Yes |  |
| **[rdup](https://github.com/miekg/rdup)** | [rdup](https://aur.archlinux.org/packages/rdup/) (AUR) | C | tar.gz | gpg, blowfish and others | ? | ? | ? | Yes | ? | No | Yes | Yes | No | GPLv3 |  | No | Set of command-line tools. |
| **[rsnapshot](Rsnapshot.md)** | [rsnapshot](https://archlinux.org/packages/?name=rsnapshot) | rsync | No | No | Yes | Yes | ? | ? | ? | ? | Yes [\[68\]](https://rsnapshot.org/rsnapshot/docs/docbook/rest.html) | Yes | No | GPLv2 | Win32 | Yes [\[69\]](https://github.com/rsnapshot/rsnapshot/issues/191#issuecomment-562460327) |  |
| **[Timeshift](Timeshift.md)** | [timeshift](https://archlinux.org/packages/?name=timeshift) | rsync | No | No | rsync | rsync | ? | ? | ? | ? | Yes | Yes | GTK | GPLv3 | Designed for full-system backups to dedicated devices. | Yes |  |

### Network oriented

> **This article or section needs expansion.** **Reason:** Fill in the blanks. *Encrypted transfer* column: What does *Internet transfers only* mean? (Discuss in [Talk:Synchronization and backup programs](https://wiki.archlinux.org/title/Talk:Synchronization_and_backup_programs))

These applications have been designed to centralize the backup of several machines connected to a network, through a server-client model. In general they are more complicated to deploy, compared to [#Single machine](Synchronization_and_backup_programs.md#single-machine) solutions.

**Specific legend:**

- **Control direction**: Pull: server logs into client. Push: client initiates backup session.
- **Increment type**: the strategy used to reduce used space by deduplicating data (i.e., besides compression).
  - **file-based**: if a file is modified, the entire new version is stored at each snapshot.
    - **hard-links**: whether unmodified files are stored as hard links to previous versions.
  - **chunk-based**: only the modified *parts* of files are stored at each snapshot.

| Name | Package | Implementation | Control direction | Compressed storage | Encrypted storage | Delta transfer | Encrypted transfer | FS metadata | Easy access | Resumable | Handles renames | Increment type | CLI | Other interfaces | Licence | Other platforms | Maintained | Specificity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **[BackupPC](BackupPC.md)** | [backuppc](https://archlinux.org/packages/?name=backuppc) | Perl | Pull | Yes | No | Yes | Yes | Yes | No | No | ? | file-based, hard links [\[70\]](https://backuppc.sourceforge.net/faq/BackupPC.html#Backup-basics) | Yes | Web | GPLv2 | Any (no client needed) | Yes | Identical files across backups of the same or different clients are stored only once. |
| **[Bacula](https://www.bacula.org)** | [bacula\*](https://aur.archlinux.org/packages/?K=bacula) | C++ | Pull | Yes | Yes | ? | Yes | ? | ? | Yes | ? | file-based [\[71\]](https://burp.grke.org/why.html) | Yes | GUI, Web | AGPLv3 | Windows, macOS | Yes |  |
| **[Bareos](Bareos.md)** | [bareos\*](https://aur.archlinux.org/packages/?K=bareos) | C++ (Bacula fork) | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | AGPLv3 |  | Yes |  |
| **[burp](https://burp.grke.org)** | [burp-backup](https://aur.archlinux.org/packages/burp-backup/) (AUR) | librsync | Push | Yes | Yes | Yes | Yes | Yes | ? | Yes | ? | chunk-based [\[72\]](https://burp.grke.org/why.html) | Yes | [burp-ui](https://git.ziirish.me/ziirish/burp-ui) | AGPLv3 | Windows, macOS | Yes |  |
| **[SafeKeep](https://safekeep.sourceforge.net/)** | [safekeep](https://aur.archlinux.org/packages/safekeep/) (AUR) | rdiff-backup | Pull | No | No | ? | Yes | ? | ? | ? | ? | chunk-based [\[73\]](https://safekeep.sourceforge.net/safekeep.html) | Yes | Yes | GPLv2 |  | No | Integrates with [LVM](LVM.md) and databases to create consistent backups. Bandwidth throttling. |
| **[Synbak](https://github.com/ugoviti/synbak)** | [synbak](https://archlinux.org/packages/?name=synbak) | Multitool wrapper | ? | Yes | No | Yes | Yes | Yes | ? | ? | ? | ? | No | Web | GPLv3 |  | Yes | Unifies several backup methods. |
| **[UrBackup](https://www.urbackup.org)** | [urbackup\*](https://aur.archlinux.org/packages/?K=urbackup) | C++ | Pull | No | No | Yes | Internet transfers only | Yes | Yes | Yes | Yes | file-based,hard-links and symlinks[\[74\]](https://blog.urbackup.org/156/symbolically-linking-directories-during-incremental-file-backups)/chunk-based CoW-Snapshots[\[75\]](https://blog.urbackup.org/83/file-backup-storage-with-btrfs-snapshots) | Yes (client) | GUI, Web | AGPLv3+ | Windows, macOS | Yes | Identical files across backups of the same or different clients are stored only once. Integrates with LVM, dattobd and btrfs for file system snapshots. |

## Version control systems

While [version control systems](https://en.wikipedia.org/wiki/version_control_system) are mostly used for source code, they can track any files in a directory.

See [List of applications/Utilities#Version control systems](List_of_applications/Utilities/development.md#version-control-systems) and [dotfiles](Dotfiles.md).

## See also

- [Backing up Linux and other Unix(-like) systems](https://www.halfgaar.net/backing-up-unix)
- [Exhaustive list of backup solutions for Linux](https://github.com/restic/others)
- [Mirroring an Entire Site using Rsync over SSH](https://www.askapache.com/security/mirror-rsync-ssh/)
- [rsync-snapshots.sh](https://github.com/artur-shaik/rsync-snapshots) — Local and remote snapshot backup using rsync with hard links
