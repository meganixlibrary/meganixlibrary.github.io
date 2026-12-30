---
title: "Overview of the Linux Virtual File System: The File Object"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/filesystems/vfs.html#id2"
license: "GPL-2.0-only"
part_of: "filesystems/vfs.md"
---

# Overview of the Linux Virtual File System: The File Object

A file object represents a file opened by a process. This is also known as an "open file description" in POSIX parlance.

## struct file_operations

This describes how the VFS can manipulate an open file. As of kernel 4.18, the following members are defined:

```c
struct file_operations {
        struct module *owner;
        fop_flags_t fop_flags;
        loff_t (*llseek) (struct file *, loff_t, int);
        ssize_t (*read) (struct file *, char __user *, size_t, loff_t *);
        ssize_t (*write) (struct file *, const char __user *, size_t, loff_t *);
        ssize_t (*read_iter) (struct kiocb *, struct iov_iter *);
        ssize_t (*write_iter) (struct kiocb *, struct iov_iter *);
        int (*iopoll)(struct kiocb *kiocb, struct io_comp_batch *,
                        unsigned int flags);
        int (*iterate_shared) (struct file *, struct dir_context *);
        __poll_t (*poll) (struct file *, struct poll_table_struct *);
        long (*unlocked_ioctl) (struct file *, unsigned int, unsigned long);
        long (*compat_ioctl) (struct file *, unsigned int, unsigned long);
        int (*mmap) (struct file *, struct vm_area_struct *);
        int (*open) (struct inode *, struct file *);
        int (*flush) (struct file *, fl_owner_t id);
        int (*release) (struct inode *, struct file *);
        int (*fsync) (struct file *, loff_t, loff_t, int datasync);
        int (*fasync) (int, struct file *, int);
        int (*lock) (struct file *, int, struct file_lock *);
        unsigned long (*get_unmapped_area)(struct file *, unsigned long, unsigned long, unsigned long, unsigned long);
        int (*check_flags)(int);
        int (*flock) (struct file *, int, struct file_lock *);
        ssize_t (*splice_write)(struct pipe_inode_info *, struct file *, loff_t *, size_t, unsigned int);
        ssize_t (*splice_read)(struct file *, loff_t *, struct pipe_inode_info *, size_t, unsigned int);
        void (*splice_eof)(struct file *file);
        int (*setlease)(struct file *, int, struct file_lease **, void **);
        long (*fallocate)(struct file *file, int mode, loff_t offset,
                          loff_t len);
        void (*show_fdinfo)(struct seq_file *m, struct file *f);
#ifndef CONFIG_MMU
        unsigned (*mmap_capabilities)(struct file *);
#endif
        ssize_t (*copy_file_range)(struct file *, loff_t, struct file *,
                        loff_t, size_t, unsigned int);
        loff_t (*remap_file_range)(struct file *file_in, loff_t pos_in,
                                   struct file *file_out, loff_t pos_out,
                                   loff_t len, unsigned int remap_flags);
        int (*fadvise)(struct file *, loff_t, loff_t, int);
        int (*uring_cmd)(struct io_uring_cmd *ioucmd, unsigned int issue_flags);
        int (*uring_cmd_iopoll)(struct io_uring_cmd *, struct io_comp_batch *,
                                unsigned int poll_flags);
        int (*mmap_prepare)(struct vm_area_desc *);
};
```

Again, all methods are called without any locks being held, unless otherwise noted.

- `llseek`

  called when the VFS needs to move the file position index

- `read`

  called by read(2) and related system calls

- `read_iter`

  possibly asynchronous read with iov_iter as destination

- `write`

  called by write(2) and related system calls

- `write_iter`

  possibly asynchronous write with iov_iter as source

- `iopoll`

  called when aio wants to poll for completions on HIPRI iocbs

- `iterate_shared`

  called when the VFS needs to read the directory contents

- `poll`

  called by the VFS when a process wants to check if there is activity on this file and (optionally) go to sleep until there is activity. Called by the select(2) and poll(2) system calls

- `unlocked_ioctl`

  called by the ioctl(2) system call.

- `compat_ioctl`

  - **called by the ioctl(2) system call when 32 bit system calls are**

    used on 64 bit kernels.

- `mmap`

  called by the mmap(2) system call. Deprecated in favour of `mmap_prepare`.

- `open`

  called by the VFS when an inode should be opened. When the VFS opens a file, it creates a new "struct file". It then calls the open method for the newly allocated file structure. You might think that the open method really belongs in "struct inode_operations", and you may be right. I think it's done the way it is because it makes filesystems simpler to implement. The open() method is a good place to initialize the "private_data" member in the file structure if you want to point to a device structure

- `flush`

  called by the close(2) system call to flush a file

- `release`

  called when the last reference to an open file is closed

- `fsync`

  called by the fsync(2) system call. Also see the section above entitled "Handling errors during writeback".

- `fasync`

  called by the fcntl(2) system call when asynchronous (non-blocking) mode is enabled for a file

- `lock`

  called by the fcntl(2) system call for F_GETLK, F_SETLK, and F_SETLKW commands

- `get_unmapped_area`

  called by the mmap(2) system call

- `check_flags`

  called by the fcntl(2) system call for F_SETFL command

- `flock`

  called by the flock(2) system call

- `splice_write`

  called by the VFS to splice data from a pipe to a file. This method is used by the splice(2) system call

- `splice_read`

  called by the VFS to splice data from file to a pipe. This method is used by the splice(2) system call

- `setlease`

  called by the VFS to set or release a file lock lease. setlease implementations should call generic_setlease to record or remove the lease in the inode after setting it.

- `fallocate`

  called by the VFS to preallocate blocks or punch a hole.

- `copy_file_range`

  called by the copy_file_range(2) system call.

- `remap_file_range`

  called by the ioctl(2) system call for FICLONERANGE and FICLONE and FIDEDUPERANGE commands to remap file ranges. An implementation should remap len bytes at pos_in of the source file into the dest file at pos_out. Implementations must handle callers passing in len == 0; this means "remap to the end of the source file". The return value should the number of bytes remapped, or the usual negative error code if errors occurred before any bytes were remapped. The remap_flags parameter accepts REMAP_FILE\_\* flags. If REMAP_FILE_DEDUP is set then the implementation must only remap if the requested file ranges have identical contents. If REMAP_FILE_CAN_SHORTEN is set, the caller is ok with the implementation shortening the request length to satisfy alignment or EOF requirements (or any other reason).

- `fadvise`

  possibly called by the fadvise64() system call.

- `mmap_prepare`

  Called by the mmap(2) system call. Allows a VFS to set up a file-backed memory mapping, most notably establishing relevant private state and VMA callbacks.

Note that the file operations are implemented by the specific filesystem in which the inode resides. When opening a device node (character or block special) most filesystems will call special support routines in the VFS which will locate the required device driver information. These support routines replace the filesystem file operations with those for the device driver, and then proceed to call the new open() method for the file. This is how opening a device file in the filesystem eventually ends up calling the device driver open() method.
