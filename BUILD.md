# Homebrew Mania PS5 v1.0.0 — build recovery guide

Developer: Ryonsagain. Title ID: PPSA99007. Baseline: RC3B-Cubezzzz.

Historical environment: Linux Mint x86-64, LLVM/Clang 18, PS5 Payload SDK, Python 3, CMake, Meson, Ninja and Make.

The SDK setup recipe pins [v0.42](https://github.com/ps5-payload-dev/sdk/releases/tag/v0.42), archive SHA-256 `8cfbc7cd5811e719eb4f0c47eea668d3dc7b40bc8ab11c4a5031d40c23ec02da`. Exact installed SDK provenance is unverified.

Build sequence: prepare toolchain; build native runtime, Mesa/OpenGNM PSBC, FFmpeg 6.1.1, cURL 8.24.0, Mbed TLS 4.3.0/TF-PSA-Crypto, Lua 5.1.1 and other dependencies; compile game and gameplay engine; link; convert using ps5-native-tool; package SELF (magic 0x1D3D154F); assemble PPSA99007; validate on hardware.

Private source staging preserves historical native compile/link/convert recipes, FFmpeg configuration and link input records. These require path adaptation and dependency preparation. The original USB linking stub is excluded from redistribution. A replacement generated from 61 exported symbol names using GNU assembler and LLVM LLD 18.1.3 was validated in Stage 28G. The replacement produced byte-identical linked ELF, converted ELF and signed SELF using existing release objects. The generation script and validated link/conversion recipes are preserved in private source staging under `build-config/usb-stub/`. The stub is link-time only, not a console runtime module. Historical paths require adaptation. This does not establish an independent source-only rebuild.

Additional validation: staged game source preparation and compilation passed (the rebuilt object had 521 matching sections and one differing string section attributed to a source-path difference). Portable FFmpeg configuration passed; a complete dependency rebuild was not performed. A generated linker group and portable link/conversion templates reproduced the release ELF and SELF byte-for-byte using existing release objects. See [publication candidate validation](docs/releases/v1.0.0-validation.md).

This is a draft recovery guide, not a verified clean build procedure. Corresponding source publication is pending. See THIRD_PARTY_NOTICES.md.
