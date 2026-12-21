# RC3B — Cubezzzz validation

Title ID: PPSA99007

## Hardware acceptance

Developer-reported pass: startup, Cubezzzz animation, return to Options, reopening and gameplay regression.

## Packaging

Initial RC3 failed startup because a raw ELF was packaged as eboot.bin. RC3B uses the native SELF packaging stage. SELF header, executable replacement, ZIP integrity and byte equality of all other RC2 assets passed. RC2 artifact verification passed.

- ZIP: `PPSA99007-Homebrew-Mania-PS5-RC3B-Cubezzzz.zip`
- ZIP SHA-256: `61edab9d136485f3a7cb441f9b576d3e17b3df00bc1aaaa388f89ff9976ae8ea`
- SELF SHA-256: `4e3570972f4713e0102487a5449d59399f8de3ea439c13c5671f1e1a3590f219`

Local RC3B checkpoint freeze completed: 17 manifest entries verified, source gzip and ZIP integrity passed, packaged SELF matched checkpoint, RC2 verified, and checkpoint made read-only (224 MB). Complete release preflight, licensing and public distribution remain pending. Hardware results are developer-reported, not independently reproduced.
