# Third-party notices — Homebrew Mania PS5 v1.0.0

Developer: Ryonsagain with AI assistance. Intended project license: GPL-3.0-or-later, consistent with the PS4 project. Third-party components retain their respective licenses.

## Upstream acknowledgments

- [StepMania](https://github.com/stepmania/stepmania) — chart formats and gameplay conventions.
- [ITGmania](https://github.com/itgmania/itgmania) — gameplay, timing and evaluation reference.
- [Simply Love](https://github.com/Simply-Love/Simply-Love-SM5) — theme, interface and visual design reference; preserve GPL-3.0-or-later license and original asset notices.

The project developer reports that an ITGmania contributor contributed to the PS4 version and approved GPL-3.0 licensing. The exact contribution, identity and scope of permission have not yet been independently documented.

## PS5 dependency inventory

Preserve original license texts, copyright notices and applicable corresponding source/build materials for:

- PS5 Payload SDK (historical setup recipe references v0.42; installed provenance pending).
- PS5 OpenGL and native runtime (preserve upstream notices).
- Mesa and OpenGNM PSBC (component-specific notices).
- FFmpeg 6.1.1 (historical configuration disables GPL and nonfree options; verify applicable LGPL obligations).
- cURL 8.24.0, Mbed TLS 4.3.0 and TF-PSA-Crypto.
- Lua 5.1.1, miniz, minimp3, dr_wav, stb_image, TinySHA1 and QR Code generator.
- Fonts and other bundled assets: preserve original notices and verify provenance.

The original USB linking stub is excluded from source publication. A generated link-only replacement with 61 matching exported symbols reproduced the original release executable using existing objects (see BUILD.md). Exact installed SDK provenance and complete source review are still pending.

## Assets and release status

No playable song packs are intended in the PS5 release. The inherited diagnostic home-screen audio (`sce_sys/snd0.at9`) was removed from the binary publication candidate; all other ZIP entries were verified unchanged. Menu audio and visual assets require their own applicable permissions. Inherited PS4 assets are not automatically cleared by GPL licensing of the game code. Preserve original Simply Love attribution files and Starlight credits (Luna / ChatGPT by OpenAI and Ryonsagain).

This is a release-preparation inventory, not a complete license bundle or certification of redistribution rights. Corresponding source completeness, asset permissions and final publication review remain pending.
