# TvMad MusicBox Picons PL

Radio picon database for TvMad OS Core / MusicBox.

## Version 1.0.0

- 370 optimized indexed PNG logos, 220 × 220 pixels, with transparency.
- 688 matched entries from a snapshot of 946 Polish radio catalog entries.
- Schema 2 station matching index inside PL-picons.zip.
- UUID matching first, exact normalized names/aliases second, optional explicitly marked network logos third.
- SHA256 verification and local caching.

## Download

Release v1.0.0 is prepared; download links become available once the release assets are published.

- [Releases](https://github.com/tvmadprodev/musicbox-picons/releases)
- [PL-picons.zip](https://github.com/tvmadprodev/musicbox-picons/releases/latest/download/PL-picons.zip)
- [manifest.json](https://github.com/tvmadprodev/musicbox-picons/releases/latest/download/manifest.json)

## Integration

Download the manifest and archive, verify archive size and SHA256, extract into a staging directory, validate the index and PNG hashes, and atomically replace the local cache. No network requests should be made during scrolling. The reference resolver in resolve_picon.py uses the index.json extracted from the archive. The index is a catalog snapshot, not proof of current coverage or independent verification of every logo. Network logos are not dedicated station logos.

## Rights

Logos and trademarks belong to their respective owners. This repository does not grant rights to third-party artwork. Most source records do not specify a reuse license. Verify permissions and attribution requirements before publishing artwork.
