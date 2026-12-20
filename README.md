# Contra III SNES — iOS Port

A native iOS port of **Contra III: The Alien Wars** (Super Nintendo, USA),
built on [snesrecomp](https://github.com/RetroPortingToolKit/snesrecomp), the
SNES static-recompilation framework. The game runs on iPhone in landscape,
with the original 4:3 picture untouched in the center and all touch controls
living in the sidebars — nothing is stretched and no gameplay is ever covered.

> **Bring your own ROM.** No ROM is included in this repository or in the
> IPA, and no ROM-derived generated code is committed. You must legally own
> a copy of the game and import your own dump on first launch.

- **Bundle ID:** `com.contra3.snes`
- **IPA name:** `Contra3SNES.ipa` (unsigned — sign with your own method)
- **Platform:** iPhone, landscape only, iOS 15+

## Status

Early development. The port uses the same proven iOS shell as the Killer
Instinct SNES port: sidebar touch controls, settings, cheat menu,
controllers, local 2P co-op and haptics. The USA ROM identity is verified
(probe: LoROM, 1 MiB, no coprocessor, no SRAM, checksum valid; reset
$8000, NMI $819b), generation produces 4 roots / 7 AOT variants in 1 bank,
and the Linux interpreter build boots through the intro into Stage 1
gameplay at ~59.9 fps (headless). Cheat addresses, iOS device performance
and touch are unverified — see [Known limits](#known-limits).

## Features

### Display

- Exact **4:3 gameplay in the center**, nearest-neighbor, never stretched,
  cropped or covered by controls.
- The SNES shell sidebars fill the rest of the screen edge to edge — no
  black borders, no inset. Extra screen width goes to the sidebars.
- **Sidebar styles:** White (light-grey SNES shell), Dark (dark grey), or
  None (pure black bars, floating buttons only). Cycle with **SIDEBAR** in
  SET.
- Optional **CRT filter** (scanlines + aperture grille, center picture
  only) in SET.
- Mode 7 overhead stages and split-screen co-op stay inside the exact 4:3
  center picture.

### Touch controls

Real SNES shapes, smooth vector-drawn at display resolution — not pixels:

- **Left sidebar:** D-pad (charcoal cross in a circular dish, arrow
  markers, center pivot), **L** shoulder, angled **Select** pill, **CHEAT**
  button.
- **Right sidebar:** **X / Y / A / B** diamond, **R** shoulder, angled
  **Start** pill, **SET** button, **TOUCH P1/P2** seat switch.
- **Pad styles:** **US** (concave lavender X/Y, convex purple A/B) or
  **PAL/Japan** (X blue, A red, Y green, B yellow) — same shapes, color
  only. Switch with **PAD STYLE** in SET; works in every sidebar style.
- **Button letters** in Noto Sans Display ExtraBold, centered on every
  button and menu item, auto-fitted so long labels never overflow.
- **Press animation:** buttons sink, darken and lose their shadow;
  CHEAT/SET/TOUCH flash purple. The **D-pad tilts** toward the pressed
  direction instead of just highlighting.
- **Swipe between buttons** (default **ON**): slide your finger across
  buttons and each one presses as you cross it — no need to lift and tap.
  Toggle with **SWIPE BTNS** in SET. A haptic tick fires on button change
  while swiping.
- Multi-touch: every finger is tracked separately, D-pad diagonals work.
  Hold **Y** to shoot, **B** to jump, **X** to switch weapons, **A** for
  the bomb, **L/R** to lock aim or rotate in overhead stages.
- **Button opacity** slider (20–100%) in SET, applies to all controls and
  menus in every sidebar style.
- **Edit layout** mode in SET: drag each control group (CHEAT, SET, L, R,
  D-pad, Select, Start, TOUCH, ABXY cluster) anywhere inside its sidebar —
  groups are clamped so they can never enter or cover the gameplay.
  **DONE** returns to settings, **RESET** restores default positions.
- All settings and layout positions persist between launches
  (`c3_settings.ini`).

### Controllers and local 2P co-op

- Bluetooth / wired gamepads work through SDL (MFi, Xbox, PlayStation and
  more), two seats — **local 2-player co-op** on one phone, including the
  split-screen overhead stages.
- **TOUCH P1/P2** switches which player the touch controls drive, so one
  player can use touch and the other a controller.

### Haptics

- **Button haptics:** light impact on every button press (and on swipe
  button changes).
- **Hit haptics:** heavy impact when your soldier takes a hit or loses a
  life. The **HIT HAPTIC** toggle is in SET now; the effect switches on
  once a lives/health RAM address is verified in-game against the ROM.
- Both toggle separately in SET (**BTN HAPTIC** / **HIT HAPTIC**).

### Settings (SET button)

| Setting | What it does |
|---|---|
| CRT FILTER | Scanlines + aperture grille over the gameplay |
| BTN HAPTIC | Haptic tick on button presses |
| HIT HAPTIC | Haptic thump when a hit lands |
| SIDEBAR | White / Dark / None sidebar style |
| PAD STYLE | US purple/lavender or PAL colorful buttons |
| OPACITY | Button opacity slider, 20–100% |
| SWIPE BTNS | Swipe-between-buttons on/off (default on) |
| EDIT LAYOUT | Drag control groups to custom positions |
| TOUCH P1/P2 | Which player touch controls drive |

**BACK** (top of either sidebar) closes the menu back to the controls.

### Cheats (CHEAT button)

Tap a cheat to toggle it — no button combos to memorize. **BACK** closes
the menu. These are USA-version RAM toggles based on published Pro Action
Replay / Game Genie effects. The menu, toggle state and persistence are
live; each RAM address must be verified in-game against the supplied ROM
before its poke is enabled, so effects switch on per verified address
rather than being claimed working sight-unseen:

- **INF LIVES** / **INF LIVES P2** — infinite lives per player, side-view
  and overhead stages
- **INF BOMBS** / **INF BOMBS P2** — infinite screen-clearing bombs per
  player
- **INF BARRIER** / **INF BARRIER P2** — infinite barrier/health rings per
  player
- **INVINCIBLE** / **INVINCIBLE P2** — cannot be hurt, side-view stages
- **INVINCIBLE TOP** — cannot be hurt, overhead stages
- **INF CONTINUES** — unlimited continues
- **30 LIVES** / **99 LIVES** — unlock 30 and 99 lives in the Options
  screen
- **STAGE SELECT** — access the stage select screen
- **FIGHT BOSSES** — boss fights from stage select
- **SOUND TEST** — go to the sound test instead of the title screen
- **MAX SCORE** / **MAX SCORE P2** — maxed score per player

Note: the famous 30-lives, stage-select and sound-test button codes only
work on the Japanese version (Contra Spirits) — they were removed from the
USA release. The toggles above give the same effects on the USA ROM.

## ROM import

No ROM ships in the IPA. On first launch the app shows a clear
**"No ROM imported"** screen (never a black screen) with an **Import ROM**
button:

1. Tap **Import ROM** and pick your own Contra III dump in Files.
2. It is copied into the app's Documents directory as `Contra3.sfc`.
   Later launches boot straight into the game.

You can also copy the ROM into **Files → On My iPhone → Contra III**
before launching and it is auto-detected. A wrong-revision ROM gets an
on-screen message saying so, with another chance to import.

### Exact ROM required

Only one revision is supported — **Contra III: The Alien Wars USA**:

| | |
|---|---|
| Mapping | LoROM |
| Region | USA |
| Coprocessor | none |
| SRAM | none |
| Size | 1 MB (1,048,576 bytes headerless) |
| CRC32 (headerless) | `84da7cfe` |
| SHA-256 (headerless) | `a93ea87fc835c530b5135c5294433d15eef6dbf656144b387e89ac19cf864996` |

Both file types are accepted:

- **`.sfc`** — headerless dump, used as-is.
- **`.smc`** — headered dump (1,049,088 bytes); the 512-byte copier header
  is stripped automatically on import.

Anything else is refused with an on-screen message instead of booting wrong.

## How it runs: interpreter build

`src/gen/` (the recompiled C) is derived from the player's ROM, so it is
never committed and the release build never sees a ROM. The shipped IPA is
built with `-DC3_INTERPRETER_ONLY=ON`: empty AOT dispatch tables and
no setup-host gate, so the imported ROM executes on snesrecomp's
interpreter tier.

A private build can link real AOT code instead: generate `src/gen/`
locally from your own ROM with `tools/regen.sh` and build with
`C3_INTERPRETER_ONLY=OFF`. It is not required to play. Promoting more
code to AOT through `recomp/symbols.toml` is future performance work.

## Download

Once the GitHub repo and Build SNES IPA workflow are live, grab the
latest **`Contra3SNES.ipa`** from Releases. Sign/install it with your own
method, launch, and import your ROM (see [ROM import](#rom-import)).

The IPA is unsigned, arm64, bundle ID `com.contra3.snes`, display
name "Contra III", landscape only. No ROM is included.

## Building locally (development)

```sh
git submodule update --init --recursive   # or: sh scripts/fetch-deps.sh
# Interpreter-only shell (no ROM needed to build):
cmake -S . -B build -DCMAKE_BUILD_TYPE=Release -DC3_INTERPRETER_ONLY=ON
cmake --build build -j
./build/Contra3SNESRecomp /path/to/Contra3.sfc
# Private AOT build once the ROM is supplied:
bash tools/regen.sh --rom /path/to/Contra3.sfc
```

`tools/regen.sh` verifies the ROM against the digests above, generates
`src/gen/*.c`, and re-syncs `recomp/funcs.h`. The ROM never has to live in
the repository; `.gitignore` blocks ROMs and `src/gen/` from ever being
committed. `C3_SIDEBAR=1` enables the sidebar touch controls on
desktop for testing.

## Project layout

| Path | What lives there |
|---|---|
| `src/main.c` | Host entry, iOS `SDL_RunApp` routing, default config |
| `src/c3_features.c` | Sidebar controls, menus, cheats, settings, layout editor |
| `src/c3_font.h` | Embedded ExtraBold letter atlas (no runtime font) |
| `ios/` | Info.plist, ROM import UI, haptics bridge, icon generator, present/platform stubs |
| `recomp/` | Analysis input: `bank*.cfg`, `symbols.toml`, `funcs.h` |
| `rom_identity.txt` | ROM digests read by build and regen |
| `scripts/fetch-deps.sh` | Clones pinned snesrecomp + recomp-ui (see `framework_pins.txt`) |
| `tools/regen.sh` | ROM → generated C pipeline (local only) |
| `src/gen/` | Generated C from your ROM. Never committed |

## Known limits

- **Early development.** Linux boot + Stage 1 gameplay verified headless;
  not yet device-verified on iPhone end to end.
- **Placeholder app icon** until cover art is supplied.
- **Interpreter-only release build.** The IPA runs the interpreter tier;
  AOT promotion is future performance work.
- **No save data.** The original cartridge has no SRAM. Settings and
  layout persist; game progress does not. No save states or rewind, by
  design.
- **No online play.** Local 2P co-op only — no rollback netplay.
- **No widescreen.** The 4:3 picture is exact; sidebars use the extra
  width. No stretching, ever.
- **Cheat addresses** are pending in-game verification against the ROM;
  toggles are inert until each address is verified. Japanese title-screen
  codes do not work on the USA ROM and are not used.
- **Hit haptics** likewise wait for a verified lives/health address.
- Very narrow screens scale sidebar controls down horizontally rather than
  covering gameplay.

## Credits

- [snesrecomp](https://github.com/RetroPortingToolKit/snesrecomp) — the
  SNES static-recompilation framework this port is built on (65816 → C
  translation, SNES hardware runtime, interpreter tier, SDL host).
- [recomp-ui](https://github.com/RetroPortingToolKit/recomp-ui) — desktop
  launcher used by local builds.
- SDL3 — windowing, input, controllers, Metal presentation on iOS.
- Contra III: The Alien Wars is a trademark of its respective owners. This
  is an unofficial fan port; no game data is distributed.

## License

This project's own source is under the license in [`LICENSE`](LICENSE).
The framework carries its own terms — see `snesrecomp/LICENSE` and
`snesrecomp/THIRD_PARTY_ATTRIBUTION.md`. Neither covers the game data,
which is not distributed here.
