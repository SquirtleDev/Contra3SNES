# Contra III iOS

Landscape app, bundle ID `com.contra3.snes`. Gameplay stays exact 4:3 in
the center; smooth SNES sidebar touch controls and the settings menu live
in the sidebars (`src/c3_features.c`, auto-enabled on iOS, `C3_SIDEBAR=1`
elsewhere). No widescreen/stretch, no covered gameplay, no pixelated
mode, no Liquid Glass.

- Touch: D-pad + L/Select/CHEAT (left sidebar), ABXY + R/Start/SET/
  TOUCH P1-P2 (right sidebar). Sidebar style White/Dark/None, US/PAL pad
  colors, opacity slider, drag-to-position layout editor, swipe between
  buttons (default on), ExtraBold centered letters, press sink/darken,
  D-pad tilt. BACK on either sidebar closes settings.
- Controllers: both seats live for local 2P co-op; TOUCH P1/P2
  chooses which player the sidebar drives.
- Settings: CRT filter, button haptics, sidebar/pad style, opacity,
  swipe, edit layout, touch seat. Persisted in `c3_settings.ini`.
- ROM import: first launch shows a clear no-ROM screen with an Import
  ROM button (document picker, `.sfc`/`.smc`). The pick is copied to
  Documents/`Contra3.sfc`; a 512-byte copier header is stripped before
  the host verifies CRC32 `84da7cfe` / SHA-256
  `a93ea87fc835c530b5135c5294433d15eef6dbf656144b387e89ac19cf864996`
  (USA, headerless 1,048,576 bytes, LoROM). Wrong revision gets an
  on-screen message and re-import, never a black screen. A ROM dropped
  into Files > On My iPhone > Contra III is auto-detected.
- CI: `-DC3_INTERPRETER_ONLY=ON` links empty dispatch tables
  (`ios/interpreter_dispatch.c`) so the imported ROM runs on the
  interpreter tier; no ROM and no `src/gen/` in CI. The Build SNES IPA
  workflow packages the unsigned `Contra3SNES.ipa` and publishes it to
  GitHub Releases. Placeholder icon from `ios/make_icon.py` until cover
  art is supplied.
- Status: USA ROM probe-verified, generation 4 roots / 7 AOT variants,
  Linux interpreter build boots into Stage 1 gameplay (~59.9 fps
  headless). iOS device/touch performance unverified; cheat RAM
  addresses pending in-game verification (toggles inert until then).
