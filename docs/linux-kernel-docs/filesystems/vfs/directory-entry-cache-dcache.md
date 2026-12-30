---
title: "Overview of the Linux Virtual File System: Directory Entry Cache (dcache)"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/filesystems/vfs.html#id3"
license: "GPL-2.0-only"
part_of: "filesystems/vfs.md"
---

# Overview of the Linux Virtual File System: Directory Entry Cache (dcache)

## struct dentry_operations

This describes how a filesystem can overload the standard dentry operations. Dentries and the dcache are the domain of the VFS and the individual filesystem implementations. Device drivers have no business here. These methods may be set to NULL, as they are either optional or the VFS uses a default. As of kernel 2.6.22, the following members are defined:

```c
struct dentry_operations {
        int (*d_revalidate)(struct inode *, const struct qstr *,
                            struct dentry *, unsigned int);
        int (*d_weak_revalidate)(struct dentry *, unsigned int);
        int (*d_hash)(const struct dentry *, struct qstr *);
        int (*d_compare)(const struct dentry *,
                         unsigned int, const char *, const struct qstr *);
        int (*d_delete)(const struct dentry *);
        int (*d_init)(struct dentry *);
        void (*d_release)(struct dentry *);
        void (*d_iput)(struct dentry *, struct inode *);
        char *(*d_dname)(struct dentry *, char *, int);
        struct vfsmount *(*d_automount)(struct path *);
        int (*d_manage)(const struct path *, bool);
        struct dentry *(*d_real)(struct dentry *, enum d_real_type type);
        bool (*d_unalias_trylock)(const struct dentry *);
        void (*d_unalias_unlock)(const struct dentry *);
};
```

- `d_revalidate`

  called when the VFS needs to revalidate a dentry. This is called whenever a name look-up finds a dentry in the dcache. Most local filesystems leave this as NULL, because all their dentries in the dcache are valid. Network filesystems are different since things can change on the server without the client necessarily being aware of it.

  This function should return a positive value if the dentry is still valid, and zero or a negative error code if it isn't.

  d_revalidate may be called in rcu-walk mode (flags & LOOKUP_RCU). If in rcu-walk mode, the filesystem must revalidate the dentry without blocking or storing to the dentry, d_parent and d_inode should not be used without care (because they can change and, in d_inode case, even become NULL under us).

  If a situation is encountered that rcu-walk cannot handle, return -ECHILD and it will be called again in ref-walk mode.

- `d_weak_revalidate`

  called when the VFS needs to revalidate a "jumped" dentry. This is called when a path-walk ends at dentry that was not acquired by doing a lookup in the parent directory. This includes "/", "." and "..", as well as procfs-style symlinks and mountpoint traversal.

  In this case, we are less concerned with whether the dentry is still fully correct, but rather that the inode is still valid. As with d_revalidate, most local filesystems will set this to NULL since their dcache entries are always valid.

  This function has the same return code semantics as d_revalidate.

  d_weak_revalidate is only called after leaving rcu-walk mode.

- `d_hash`

  called when the VFS adds a dentry to the hash table. The first dentry passed to d_hash is the parent directory that the name is to be hashed into.

  Same locking and synchronisation rules as d_compare regarding what is safe to dereference etc.

- `d_compare`

  called to compare a dentry name with a given name. The first dentry is the parent of the dentry to be compared, the second is the child dentry. len and name string are properties of the dentry to be compared. qstr is the name to compare it with.

  Must be constant and idempotent, and should not take locks if possible, and should not or store into the dentry. Should not dereference pointers outside the dentry without lots of care (eg. d_parent, d_inode, d_name should not be used).

  However, our vfsmount is pinned, and RCU held, so the dentries and inodes won't disappear, neither will our sb or filesystem module. ->d_sb may be used.

  It is a tricky calling convention because it needs to be called under "rcu-walk", ie. without any locks or references on things.

- `d_delete`

  called when the last reference to a dentry is dropped and the dcache is deciding whether or not to cache it. Return 1 to delete immediately, or 0 to cache the dentry. Default is NULL which means to always cache a reachable dentry. d_delete must be constant and idempotent.

- `d_init`

  called when a dentry is allocated

- `d_release`

  called when a dentry is really deallocated

- `d_iput`

  called when a dentry loses its inode (just prior to its being deallocated). The default when this is NULL is that the VFS calls iput(). If you define this method, you must call iput() yourself

- `d_dname`

  called when the pathname of a dentry should be generated. Useful for some pseudo filesystems (sockfs, pipefs, ...) to delay pathname generation. (Instead of doing it when dentry is created, it's done only when the path is needed.). Real filesystems probably dont want to use it, because their dentries are present in global dcache hash, so their hash should be an invariant. As no lock is held, d_dname() should not try to modify the dentry itself, unless appropriate SMP safety is used. CAUTION : d_path() logic is quite tricky. The correct way to return for example "Hello" is to put it at the end of the buffer, and returns a pointer to the first char. dynamic_dname() helper function is provided to take care of this.

  Example :

```c
static char *pipefs_dname(struct dentry *dent, char *buffer, int buflen)
{
        return dynamic_dname(dentry, buffer, buflen, "pipe:[%lu]",
                        dentry->d_inode->i_ino);
}
```

- `d_automount`

  called when an automount dentry is to be traversed (optional). This should create a new VFS mount record and return the record to the caller. The caller is supplied with a path parameter giving the automount directory to describe the automount target and the parent VFS mount record to provide inheritable mount parameters. NULL should be returned if someone else managed to make the automount first. If the vfsmount creation failed, then an error code should be returned. If -EISDIR is returned, then the directory will be treated as an ordinary directory and returned to pathwalk to continue walking.

  If a vfsmount is returned, the caller will attempt to mount it on the mountpoint and will remove the vfsmount from its expiration list in the case of failure.

  This function is only used if DCACHE_NEED_AUTOMOUNT is set on the dentry. This is set by \_\_d_instantiate() if S_AUTOMOUNT is set on the inode being added.

- `d_manage`

  called to allow the filesystem to manage the transition from a dentry (optional). This allows autofs, for example, to hold up clients waiting to explore behind a 'mountpoint' while letting the daemon go past and construct the subtree there. 0 should be returned to let the calling process continue. -EISDIR can be returned to tell pathwalk to use this directory as an ordinary directory and to ignore anything mounted on it and not to check the automount flag. Any other error code will abort pathwalk completely.

  If the 'rcu_walk' parameter is true, then the caller is doing a pathwalk in RCU-walk mode. Sleeping is not permitted in this mode, and the caller can be asked to leave it and call again by returning -ECHILD. -EISDIR may also be returned to tell pathwalk to ignore d_automount or any mounts.

  This function is only used if DCACHE_MANAGE_TRANSIT is set on the dentry being transited from.

- `d_real`

  overlay/union type filesystems implement this method to return one of the underlying dentries of a regular file hidden by the overlay.

  The 'type' argument takes the values D_REAL_DATA or D_REAL_METADATA for returning the real underlying dentry that refers to the inode hosting the file's data or metadata respectively.

  For non-regular files, the 'dentry' argument is returned.

- `d_unalias_trylock`

  if present, will be called by d_splice_alias() before moving a preexisting attached alias. Returning false prevents \_\_d_move(), making d_splice_alias() fail with -ESTALE.

  Rationale: setting FS_RENAME_DOES_D_MOVE will prevent d_move() and d_exchange() calls from the outside of filesystem methods; however, it does not guarantee that attached dentries won't be renamed or moved by d_splice_alias() finding a preexisting alias for a directory inode. Normally we would not care; however, something that wants to stabilize the entire path to root over a blocking operation might need that. See 9p for one (and hopefully only) example.

- `d_unalias_unlock`

  should be paired with `d_unalias_trylock`; that one is called after \_\_d_move() call in \_\_d_unalias().

Each dentry has a pointer to its parent dentry, as well as a hash list of child dentries. Child dentries are basically like files in a directory.

## Directory Entry Cache API

There are a number of functions defined which permit a filesystem to manipulate dentries:

- `dget`

  open a new handle for an existing dentry (this just increments the usage count)

- `dput`

  close a handle for a dentry (decrements the usage count). If the usage count drops to 0, and the dentry is still in its parent's hash, the "d_delete" method is called to check whether it should be cached. If it should not be cached, or if the dentry is not hashed, it is deleted. Otherwise cached dentries are put into an LRU list to be reclaimed on memory shortage.

- `d_drop`

  this unhashes a dentry from its parents hash list. A subsequent call to dput() will deallocate the dentry if its usage count drops to 0

- `d_delete`

  delete a dentry. If there are no other open references to the dentry then the dentry is turned into a negative dentry (the d_iput() method is called). If there are other references, then d_drop() is called instead

- `d_add`

  add a dentry to its parents hash list and then calls d_instantiate()

- `d_instantiate`

  add a dentry to the alias hash list for the inode and updates the "d_inode" member. The "i_count" member in the inode structure should be set/incremented. If the inode pointer is NULL, the dentry is called a "negative dentry". This function is commonly called when an inode is created for an existing negative dentry

- `d_lookup`

  look up a dentry given its parent and path name component It looks up the child of that given name from the dcache hash table. If it is found, the reference count is incremented and the dentry is returned. The caller must use dput() to free the dentry when it finishes using it.
