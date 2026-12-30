---
title: "Overview of the Linux Virtual File System: The Superblock Object"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/filesystems/vfs.html#the-superblock-object"
license: "GPL-2.0-only"
part_of: "filesystems/vfs.md"
---

# Overview of the Linux Virtual File System: The Superblock Object

A superblock object represents a mounted filesystem.

## struct super_operations

This describes how the VFS can manipulate the superblock of your filesystem. The following members are defined:

```c
struct super_operations {
        struct inode *(*alloc_inode)(struct super_block *sb);
        void (*destroy_inode)(struct inode *);
        void (*free_inode)(struct inode *);

        void (*dirty_inode) (struct inode *, int flags);
        int (*write_inode) (struct inode *, struct writeback_control *wbc);
        int (*drop_inode) (struct inode *);
        void (*evict_inode) (struct inode *);
        void (*put_super) (struct super_block *);
        int (*sync_fs)(struct super_block *sb, int wait);
        int (*freeze_super) (struct super_block *sb,
                                enum freeze_holder who);
        int (*freeze_fs) (struct super_block *);
        int (*thaw_super) (struct super_block *sb,
                                enum freeze_wholder who);
        int (*unfreeze_fs) (struct super_block *);
        int (*statfs) (struct dentry *, struct kstatfs *);
        int (*remount_fs) (struct super_block *, int *, char *);
        void (*umount_begin) (struct super_block *);

        int (*show_options)(struct seq_file *, struct dentry *);
        int (*show_devname)(struct seq_file *, struct dentry *);
        int (*show_path)(struct seq_file *, struct dentry *);
        int (*show_stats)(struct seq_file *, struct dentry *);

        ssize_t (*quota_read)(struct super_block *, int, char *, size_t, loff_t);
        ssize_t (*quota_write)(struct super_block *, int, const char *, size_t, loff_t);
        struct dquot **(*get_dquots)(struct inode *);

        long (*nr_cached_objects)(struct super_block *,
                                struct shrink_control *);
        long (*free_cached_objects)(struct super_block *,
                                struct shrink_control *);
};
```

All methods are called without any locks being held, unless otherwise noted. This means that most methods can block safely. All methods are only called from a process context (i.e. not from an interrupt handler or bottom half).

- `alloc_inode`

  this method is called by alloc_inode() to allocate memory for struct inode and initialize it. If this function is not defined, a simple 'struct inode' is allocated. Normally alloc_inode will be used to allocate a larger structure which contains a 'struct inode' embedded within it.

- `destroy_inode`

  this method is called by destroy_inode() to release resources allocated for struct inode. It is only required if ->alloc_inode was defined and simply undoes anything done by ->alloc_inode.

- `free_inode`

  this method is called from RCU callback. If you use call_rcu() in ->destroy_inode to free 'struct inode' memory, then it's better to release memory in this method.

- `dirty_inode`

  this method is called by the VFS when an inode is marked dirty. This is specifically for the inode itself being marked dirty, not its data. If the update needs to be persisted by fdatasync(), then I_DIRTY_DATASYNC will be set in the flags argument. I_DIRTY_TIME will be set in the flags in case lazytime is enabled and struct inode has times updated since the last ->dirty_inode call.

- `write_inode`

  this method is called when the VFS needs to write an inode to disc. The second parameter indicates whether the write should be synchronous or not, not all filesystems check this flag.

- `drop_inode`

  called when the last access to the inode is dropped, with the inode->i_lock spinlock held.

  This method should be either NULL (normal UNIX filesystem semantics) or "inode_just_drop" (for filesystems that do not want to cache inodes - causing "delete_inode" to always be called regardless of the value of i_nlink)

  The "inode_just_drop()" behavior is equivalent to the old practice of using "force_delete" in the put_inode() case, but does not have the races that the "force_delete()" approach had.

- `evict_inode`

  called when the VFS wants to evict an inode. Caller does *not* evict the pagecache or inode-associated metadata buffers; the method has to use truncate_inode_pages_final() to get rid of those. Caller makes sure async writeback cannot be running for the inode while (or after) ->evict_inode() is called. Optional.

- `put_super`

  called when the VFS wishes to free the superblock (i.e. unmount). This is called with the superblock lock held

- `sync_fs`

  called when VFS is writing out all dirty data associated with a superblock. The second parameter indicates whether the method should wait until the write out has been completed. Optional.

- `freeze_super`

  Called instead of ->freeze_fs callback if provided. Main difference is that ->freeze_super is called without taking down_write(&sb->s_umount). If filesystem implements it and wants ->freeze_fs to be called too, then it has to call ->freeze_fs explicitly from this callback. Optional.

- `freeze_fs`

  called when VFS is locking a filesystem and forcing it into a consistent state. This method is currently used by the Logical Volume Manager (LVM) and ioctl(FIFREEZE). Optional.

- `thaw_super`

  called when VFS is unlocking a filesystem and making it writable again after ->freeze_super. Optional.

- `unfreeze_fs`

  called when VFS is unlocking a filesystem and making it writable again after ->freeze_fs. Optional.

- `statfs`

  called when the VFS needs to get filesystem statistics.

- `remount_fs`

  called when the filesystem is remounted. This is called with the kernel lock held

- `umount_begin`

  called when the VFS is unmounting a filesystem.

- `show_options`

  called by the VFS to show mount options for /proc/\<pid>/mounts and /proc/\<pid>/mountinfo. (see "Mount Options" section)

- `show_devname`

  Optional. Called by the VFS to show device name for /proc/\<pid>/{mounts,mountinfo,mountstats}. If not provided then '(struct mount).mnt_devname' will be used.

- `show_path`

  Optional. Called by the VFS (for /proc/\<pid>/mountinfo) to show the mount root dentry path relative to the filesystem root.

- `show_stats`

  Optional. Called by the VFS (for /proc/\<pid>/mountstats) to show filesystem-specific mount statistics.

- `quota_read`

  called by the VFS to read from filesystem quota file.

- `quota_write`

  called by the VFS to write to filesystem quota file.

- `get_dquots`

  called by quota to get 'struct dquot' array for a particular inode. Optional.

- `nr_cached_objects`

  called by the sb cache shrinking function for the filesystem to return the number of freeable cached objects it contains. Optional.

- `free_cache_objects`

  called by the sb cache shrinking function for the filesystem to scan the number of objects indicated to try to free them. Optional, but any filesystem implementing this method needs to also implement ->nr_cached_objects for it to be called correctly.

  We can't do anything with any errors that the filesystem might encountered, hence the void return type. This will never be called if the VM is trying to reclaim under GFP_NOFS conditions, hence this method does not need to handle that situation itself.

  Implementations must include conditional reschedule calls inside any scanning loop that is done. This allows the VFS to determine appropriate scan batch sizes without having to worry about whether implementations will cause holdoff problems due to large scan batch sizes.

Whoever sets up the inode is responsible for filling in the "i_op" field. This is a pointer to a "struct inode_operations" which describes the methods that can be performed on individual inodes.

## struct xattr_handler

On filesystems that support extended attributes (xattrs), the s_xattr superblock field points to a NULL-terminated array of xattr handlers. Extended attributes are name:value pairs.

- `name`

  Indicates that the handler matches attributes with the specified name (such as "system.posix_acl_access"); the prefix field must be NULL.

- `prefix`

  Indicates that the handler matches all attributes with the specified name prefix (such as "user."); the name field must be NULL.

- `list`

  Determine if attributes matching this xattr handler should be listed for a particular dentry. Used by some listxattr implementations like generic_listxattr.

- `get`

  Called by the VFS to get the value of a particular extended attribute. This method is called by the getxattr(2) system call.

- `set`

  Called by the VFS to set the value of a particular extended attribute. When the new value is NULL, called to remove a particular extended attribute. This method is called by the setxattr(2) and removexattr(2) system calls.

When none of the xattr handlers of a filesystem match the specified attribute name or when a filesystem doesn't support extended attributes, the various `*xattr(2)` system calls return -EOPNOTSUPP.
