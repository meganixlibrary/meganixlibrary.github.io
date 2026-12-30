---
title: "systemd.netdev(5): [MACsecTransmitAssociation] Section Options"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.netdev.html#%5BMACsecTransmitAssociation%5D%20Section%20Options"
license: "LGPL-2.1-or-later"
summary: "Virtual Network Device configuration"
part_of: "systemd.netdev.5.md"
---

# systemd.netdev(5): [MACsecTransmitAssociation] Section Options

The [MACsecTransmitAssociation] section only applies for network devices of kind `macsec`, and accepts the following keys:

## `PacketNumber=`

Specifies the packet number to be used for replay protection and the construction of the initialization vector (along with the secure channel identifier [SCI]). Takes a value between 1-4,294,967,295. Defaults to unset.

Added in version 243.

## `KeyId=`

Specifies the identification for the key. Takes a number between 0-255. This option is compulsory, and is not set by default.

Added in version 243.

## `Key=`

Specifies the encryption key used in the transmission channel. The same key must be configured on the peer’s matching receive channel. This setting is compulsory, and is not set by default. Takes a 128-bit key encoded in a hexadecimal string, for example `dffafc8d7b9a43d5b9a3dfbbf6a30c16`.

Added in version 243.

## `KeyFile=`

Takes an absolute path to a file which contains a 128-bit key encoded in a hexadecimal string, which will be used in the transmission channel. When this option is specified, `Key=` is ignored. Note that the file must be readable by the user `systemd-network`, so it should be, e.g., owned by `root:systemd-network` with a `0640` file mode. If the path refers to an `AF_UNIX` stream socket in the file system a connection is made to it and the key read from it.

Added in version 243.

## `Activate=`

Takes a boolean. If enabled, then the security association is activated. Defaults to unset.

Added in version 243.

## `UseForEncoding=`

Takes a boolean. If enabled, then the security association is used for encoding. Only one [MACsecTransmitAssociation] section can enable this option. When enabled, `Activate=yes` is implied. Defaults to unset.

Added in version 243.
