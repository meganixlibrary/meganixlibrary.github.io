---
title: "MusicBrainz Picard"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/MusicBrainz_Picard"
license: "MIT"
updated: "2024-12-29"
revision: 19327
categories: ["Applications"]
---

# MusicBrainz Picard

> **This article or section needs to be expanded.**

[Picard](https://picard.musicbrainz.org/) is a music tagger powered by the MusicBrainz database.

## Troubleshooting

### Cannot scan songs to get AcoustOD fingerprints

Error messages like this one will show in the console when scanning songs:

```
E: 00:00:00 Fingerprint calculator failed error = No such file or directory (0)
```

MusicBrainz Picard has an optional dependency on `chromaprint`. Installing it (`nix-env -iA nixos.chromaprint` or through `configuration.nix`) will allow AcoustID fingerprinting to work.
