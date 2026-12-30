---
title: "gitfs"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Gitfs"
license: "GFDL-1.3-or-later"
categories: ["FUSE", "Version control system"]
revision: 876515
updated: "2026-05-25"
---

# gitfs

From [gitfs](https://www.presslabs.org/gitfs/docs/):

gitfs is a FUSE file system that fully integrates with git. You can mount a remote repository’s branch locally, and any subsequent changes made to the files will be automatically committed to the remote.

You can mount any repository, and all the changes you make will be automatically converted into commits. gitfs will also expose the history of the branch you’re currently working on by simulating snapshots of every commit.

gitfs is useful in places where you want to keep track of all your files, but at the same time you don’t have the possibility of organizing everything into commits yourself. A FUSE file system for git repositories, with local cache.

## Installation

[Install](Help/Reading.md#installation-of-packages) [gitfs](https://aur.archlinux.org/packages/gitfs/) (AUR).

## Usage

gitfs enables a user to mount a remote git repository as a [FUSE](Category/FUSE.md) filesystem, for example:

```
$ gitfs https://example.com/repository.git /mount/directory
```

See its documentation for [options](https://github.com/presslabs/gitfs/blob/master/docs/arguments.md/).

## Troubleshooting

### Write access to /var/lib/gitfs

`/var/lib/gitfs` needs to exist and is not automatically created. Also, if you want to mount gitfs as a regular user, make sure to make it writable for that user:

```
# mkdir /var/lib/gitfs
# chown username:users /var/lib/gitfs
```

### Write access to pygit2

On first run gitfs tries to do some self-introspection which fails, if you run it as a regular user. To remedy this, run it once as root. You do not need to actually mount anything. It is enough to show the help message as root:

```
# gitfs -h
```

### Options for use with ssh key

Gitfs (and pygit2 on which it relies) seems to be under heavy development and options change. Although [the official docs](https://www.presslabs.org/gitfs/docs/arguments/) state that the option `-o key=` can be used to change the key, it turns out that version 0.4.1-1 from AUR requires the use of `-o ssh_key=`. Note that gitfs will not ask for a passphrase, if the key is passphrase protected. It simply returns with the error:

```
_pygit2.GitError: Failed to authenticate SSH session: Callback returned error
```

It is recommended to create a separate key for this by issuing:

```
ssh-keygen
/home/user/.ssh/gitfs_rsa
<empty passphrase>
<empty passphrase again>
```

## See also

- [git worktree](https://git-scm.com/docs/git-worktree)
