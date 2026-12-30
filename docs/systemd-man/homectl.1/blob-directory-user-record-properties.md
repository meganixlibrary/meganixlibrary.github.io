---
title: "homectl(1): Blob Directory User Record Properties"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/homectl.html#Blob%20Directory%20User%20Record%20Properties"
license: "LGPL-2.1-or-later"
summary: "Create, remove, change or inspect home directories"
part_of: "homectl.1.md"
---

# homectl(1): Blob Directory User Record Properties

## `--blob=PATH`, `-b PATH`, `--blob=FILENAME=PATH`, `-b FILENAME=PATH`

Accepts either a directory path, or a file name followed by a file path. If just a directory path is specified, then the user's entire blob directory is replaced the specified path. Note that this replacement is performed before per-file manipulations are applied, which means these per-file manipulations will be applied on top of the specified directory. If a filename and file path are specified, then the single specified blob file will be overwritten with the specified path. If completely blank, the entire blob directory is emptied out (which also resets all previous blob-related flags up to this point). If a filename is specified but the corresponding path is blank, that single file will be deleted from the blob directory. All changes are performed in temporary copies of the specified files in directories, which means that the originals specified on the command line are not modified. See [User Record Blob Directories](https://systemd.io/USER_RECORD_BLOB_DIRS) for more information about blob directories.

Added in version 256.

## `--avatar=PATH`, `--login-background=PATH`

Accept a file path. If set, the specified file is used to overwrite the corresponding file in the user's blob directory. If blank, the corresponding file is deleted from the blob directory. Essentially, these options are shortcuts to `--blob=FILENAME=PATH` for the known filenames defined in [User Record Blob Directories](https://systemd.io/USER_RECORD_BLOB_DIRS).

Added in version 256.
