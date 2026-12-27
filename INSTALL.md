# Homebrew Mania PS5 — installation

Requires a homebrew-enabled PS5 and a compatible homebrew manager or mounting setup. Firmware 13.60 was hardware-tested by the developer; other firmware versions are not validated.

## v1.0.2 — recommended, permanent title ID PPSA99707

This version raises the maximum song library capacity from 512 to 20,000 and corrects song-folder permissions. Full 20,000-song stress testing remains pending.

1. Download `Homebrew-Mania-PS5-v1.0.2.zip` and its checksum from the [v1.0.2 release](https://github.com/ryonsagain/Homebrew-Mania-PS5/releases/tag/v1.0.2).
2. Verify SHA-256: `5047e4123bc4e3780ed8b1ff1b67c941b86bc9785a59df002bb02b2c0ad55f1b`.
3. Extract the ZIP, preserving the `PPSA99707` application directory.
4. Transfer the directory to a location supported by your homebrew mounting setup and launch Homebrew Mania. For the developer's USB setup, `homebrew/PPSA99707` is a working layout.
5. Supply your own compatible song files. No playable songs or song packs are included.

## Updating from v1.0.1

Back up your songs, profiles and scores. Install v1.0.2 over the existing PPSA99707 application without uninstalling; existing player data is intended to remain intact.

## Migrating from v1.0.0

The original PPSA99007 ID is also used by Yamagi Quake II. Back up and move only the old Homebrew Mania PPSA99007 application folder out of scanned homebrew locations. Do not remove a different application using that ID. Preserve existing profile, song and other player data. Do not assume system-managed saves automatically migrate to a new title ID. The older PPSA99005 diagnostic title is not part of the release.

GrooveStats is optional and disabled by default. v1.0.2 is the current recommended hardware-tested release. v1.0.1 was a historical packaging-only update to v1.0.0.
