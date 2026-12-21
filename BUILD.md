# Homebrew Mania PS5 v1.0.0 — build recovery guide

Developer: Ryonsagain. Title ID: PPSA99007. Baseline: RC3B-Cubezzzz.

Historical environment: Linux Mint x86-64, LLVM/Clang 18, PS5 Payload SDK, Python 3, CMake, Meson, Ninja and Make.

The SDK setup recipe pins [v0.42](https://github.com/ps5-payload-dev/sdk/releases/tag/v0.42), archive SHA-256 `8cfbc7cd5811e719eb4f0c47eea668d3dc7b40bc8ab11c4a5031d40c23ec02da`. Exact installed SDK provenance is unverified.

Build sequence: prepare toolchain; build native runtime, Mesa/OpenGNM PSBC, FFmpeg 6.1.1, cURL 8.24.0, Mbed TLS 4.3.0/TF-PSA-Crypto, Lua 5.1.1 and other dependencies; compile game and gameplay engine; link; convert using ps5-native-tool; package SELF (magic 0x1D3D154F); assemble PPSA99007; validate on hardware.

Private source staging preserves historical native compile/link/convert recipes, FFmpeg configuration and link input records. These require path adaptation and dependency preparation. The custom USB linking stub libSceUsbd.so (SHA-256 `be38fdce96c930d31348c4f4b867c655ff0e7729dd890856e94f3cee767fe4e8`) is absent from the installed base SDK; generation procedure and redistribution permission are unresolved. Do not redistribute it without establishing provenance and permissions.

This is a draft recovery guide, not a verified clean build procedure. Corresponding source publication is pending. See THIRD_PARTY_NOTICES.md.
