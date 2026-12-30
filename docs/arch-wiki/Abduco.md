---
title: "abduco"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Abduco"
license: "GFDL-1.3-or-later"
categories: ["Terminal multiplexers"]
revision: 811140
updated: "2024-06-23"
---

# abduco

[abduco](https://www.brain-dump.org/projects/abduco/) is a lightweight utility letting programs run independently of the controlling terminal. In that matter it is similar to [tmux](Tmux.md) and [GNU Screen](GNU_Screen.md), but without multiplexing capability.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [abduco](https://archlinux.org/packages/?name=abduco) package.

## Session management

To start `command...` in a session named `session_name` (which may be later referenced), run

```
$ abduco -c session_name command...
```

To detach, either press `Ctrl+\` or close the controlling terminal. In both cases the process will remain alive.

To reattach to a `session_name`, run

```
$ abduco -a session_name
```

Invoking `abduco` with no options prints the list of sessions.

## Limitations

The process started in an *abduco* session retains the `TERM` variable it has been invoked with. While reattaching, a compatible type of terminal must be used.

*abduco* does not provide multiple windows and multiplexing. If that is needed, use [dvtm](https://www.brain-dump.org/projects/dvtm/), *tmux*, or GNU Screen.
