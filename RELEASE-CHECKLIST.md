# Homebrew Mania PS5 v1.0.0 release checklist

Target: as soon as publication requirements are satisfied.

## Completed

- [x] Private repository, README, acknowledgments and GPL v3 license
- [x] RC2 fallback and protected RC3B checkpoint verified
- [x] RC3B hardware acceptance (developer-reported, firmware 13.60)
- [x] Validated USB link-only stub replacement and byte-identical relinking with existing objects
- [x] Portable main-game source preparation and compilation
- [x] Portable FFmpeg configuration and linker/conversion recipes validated
- [x] Private source publication candidate archived and integrity verified
- [x] Publication ZIP verified after removing inherited diagnostic home-screen audio; all remaining archive entries unchanged
- [x] Developer-reported publication ZIP installation and home-screen launch
- [x] Traced duplicate legacy application entry to separate PPSA99005 console/USB installation; legacy directory removed from scanned locations and developer reported success
- [x] Publication candidate checksums and installation/build documentation synchronized (December 21, 2026)
- [x] Source review R2 cleanup and full archive manifest verified independently on developer machine; SHA-256 matched review copy
- [x] Preliminary targeted privacy screening performed on earlier staging revision
- [x] Actual uploaded binary CRC, executable and libc identity, targeted runtime-data/PEM screening, current upstream audio identity comparison and candidate game-object source cross-reference (see [targeted final review](docs/releases/v1.0.0-targeted-review.md))

## Before public release

- [ ] Confirm complete corresponding source and usable build recipes; independent source-only build has not been demonstrated, and exact installed SDK provenance remains unverified
- [ ] Resolve third-party asset redistribution permissions and finalize notices
- [ ] Complete final publication privacy and proprietary-material review
- [ ] Finalize source archive name and checksum after review
- [ ] Finalize release notes (screenshots optional and deferred)
- [ ] Upload verified release ZIP, checksum and corresponding source
- [ ] Verify downloadable artifacts
- [x] Developer requested public release on December 21, 2026; this records approval of the release intention, not independent clearance of source or asset rights.

The developer reports that, when asking an upstream contributor for permission to use material from the contributor's project in the PS4 release, the contributor replied that GPL licensing covers everything. The developer also reports that the contributor updated the project's README and documentation after the PS4 launch. The conversation, contributor identity and scope have not been independently verified; music was not explicitly addressed. See THIRD_PARTY_NOTICES.md.

The source candidate is private review material, not a certified corresponding-source distribution. Keep RC2 as fallback and preserve the accepted RC3B checkpoint. See [validation](docs/releases/v1.0.0-validation.md). Keep the repository private until publication requirements are resolved.

## Private release draft

- [x] Private draft created with tag `v1.0.0` and all four attachments uploaded (December 21, 2026).
- [x] GitHub asset SHA-256 digests match both locally verified archives and the expected checksum sidecar contents.
- [x] Repository confirmed private and release confirmed unpublished.

This does not complete the public release checklist or certify the source archive. Do not upload the superseded source candidate or the protected recovery checkpoints.
