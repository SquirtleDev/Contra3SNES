# recomp/

Analysis input for Contra III. `tools/regen.sh` reads this directory and
writes `src/gen/` (ROM-derived, git-ignored, never committed).

| File | Owner | Notes |
|---|---|---|
| `bank*.cfg` | you, plus generated blocks | Created by regen once the ROM is probed; none exist in the skeleton |
| `symbols.toml` | you | Progressive name map; empty until the ROM is verified |
| `funcs.h` | generated | Re-synced by `tools/regen.sh` — do not hand-edit |

Expected ROM: Contra III USA, headerless 1,048,576 bytes, LoROM, no
battery SRAM, no special chip, CRC32 `84da7cfe`, SHA-256
`a93ea87fc835c530b5135c5294433d15eef6dbf656144b387e89ac19cf864996`
(see `rom_identity.txt`). A headered `.smc` copy (512-byte copier header)
verifies after stripping.

Nothing here is copied from any other Contra III recompilation project;
analysis starts from the supplied ROM with snesrecomp.
