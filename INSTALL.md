# Homebrew Mania PS5 — installation

Requires a homebrew-enabled PS5 and a compatible homebrew manager or mounting setup. Firmware 13.60 was hardware-tested by the developer; other firmware versions are not validated.

## v1.0.1 — permanent title ID PPSA99707

1. Download `Homebrew-Mania-PS5-v1.0.1.zip` and its checksum from the [v1.0.1 release](https://github.com/ryonsagain/Homebrew-Mania-PS5/releases/tag/v1.0.1).
2. Verify SHA-256: `40cd5081a5dbfdd9efd42d4470353b985106a23f96e06584b44975238d66a665`.
3. Extract the ZIP, preserving the `PPSA99707` application directory.
4. Transfer the directory to a location supported by your homebrew mounting setup and launch Homebrew Mania. For the developer's USB setup, `homebrew/PPSA99707` is a working layout.
5. Supply your own compatible song files. No playable songs or song packs are included.

## Migrating from v1.0.0

The original PPSA99007 ID is also used by Yamagi Quake II. Back up and move only the old Homebrew Mania PPSA99007 application folder out of scanned homebrew locations. Do not remove a different application using that ID. Preserve existing profile, song and other player data. Do not assume system-managed saves automatically migrate to a new title ID. The older PPSA99005 diagnostic title is not part of the release.

GrooveStats is optional and disabled by default. The v1.0.1 update is developer hardware-accepted, with the same executable as v1.0.0.
