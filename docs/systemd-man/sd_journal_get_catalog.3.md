---
title: "sd_journal_get_catalog(3)"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/sd_journal_get_catalog.html"
license: "LGPL-2.1-or-later"
summary: "Retrieve message catalog entry"
---

# sd_journal_get_catalog(3)

sd_journal_get_catalog, sd_journal_get_catalog_for_message_id — Retrieve message catalog entry

```c
#include <systemd/sd-journal.h>

int sd_journal_get_catalog(sd_journal *j, char **ret);

int sd_journal_get_catalog_for_message_id(sd_id128_t id, char **ret);
```

## Description

`sd_journal_get_catalog()` retrieves a message catalog entry for the current journal entry. This will look up an entry in the message catalog by using the `MESSAGE_ID=` field of the current journal entry. Before returning the entry all journal field names in the catalog entry text enclosed in "@" will be replaced by the respective field values of the current entry. If a field name referenced in the message catalog entry does not exist, in the current journal entry, the "@" will be removed, but the field name otherwise left untouched.

`sd_journal_get_catalog_for_message_id()` works similar to `sd_journal_get_catalog()` but the entry is looked up by the specified message ID (no open journal context is necessary for this), and no field substitution is performed.

For more information about the journal message catalog please refer to the [Journal Message Catalogs](https://systemd.io/CATALOG) documentation page.

## Return Value

`sd_journal_get_catalog()` and `sd_journal_get_catalog_for_message_id()` return 0 on success or a negative errno-style error code. If no matching message catalog entry is found, -ENOENT is returned.

On successful return, `ret` points to a new string, which must be freed with [free(3)](https://man7.org/linux/man-pages/man3/free.3.html).

## Notes

Function `sd_journal_get_catalog()` is thread-agnostic and only a single thread may operate on a given object at any given time. Multiple independent objects may be used from different threads in parallel.

Function `sd_journal_get_catalog_for_message_id()` is thread-safe and may be called from multiple threads in parallel.

Functions described here are available as a shared library, which can be compiled against and linked to with the `libsystemd` [pkg-config(1)](http://linux.die.net/man/1/pkg-config) file.

## History

`sd_journal_get_catalog()` and `sd_journal_get_catalog_for_message_id()` were added in version 196.

## See Also

[systemd(1)](systemd.1.md), [systemd.journal-fields(7)](systemd.journal-fields.7.md), [sd-journal(3)](sd-journal.3.md), [sd_journal_open(3)](sd_journal_open.3.md), [sd_journal_next(3)](sd_journal_next.3.md), [sd_journal_get_data(3)](sd_journal_get_data.3.md), [malloc(3)](https://man7.org/linux/man-pages/man3/malloc.3.html)
