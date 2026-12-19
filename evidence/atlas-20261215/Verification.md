# CompoLearn verification · 15 December 2026

Open `build/CompoLearn-final.figcraft` in FigCraft. Install `build/fonts/Geist.ttf` for the intended typography if Geist is missing. `build/compolearn-interactive.html` opens offline and embeds its own font. `build/composlearn-interactive.html` preserves the previous spelling and contains identical bytes.

## Editable design

FigCraft MCP 0.12.1 reopened the delivered master locally with no missing fonts or repairs. The 196 learning screens and 11 library boards matched the reference renders pixel for pixel. The geometry and rendering audits covered 29,570 nodes, including 6,405 frames, 14,553 vectors and 4,875 text layers. They measured 7,171 text regions across 303 renders, including additional states. No overlap or pixel findings remained in these checks. The lowest measured text contrast was 5.89 to 1.

All 196 learning screens were reachable in the prototype graph. The checks covered 1,896 routes, 2,219 interactive targets of at least 44 by 44 and four flow starts. Headless tests covered flow launches and expressions. They did not simulate pointer playback in the native presenter.

The CPU identification question uses neutral navigation. Photo questions show the relevant products. Results identify incorrect answers and explain corrections. The SSD callout clears the enclosure, the processor leaders have numbered markers, and the mobile lesson and quiz controls align at 692 px on the design boards. The review also covered result wrapping and duplicate language labels. Both languages keep English hardware names, including Storage.

## Standalone HTML

Each filename passed 46 regression cases and four offline Chromium interaction runs at widths of 320, 390, 768 and 1440 px. These runs recorded no external requests. The final shared HTML passed 1,462 layout checks across 86 views in 17 viewport and typography configurations, including 200% text and increased spacing. Checks included profiles, saved progress, bilingual navigation, answer history, previously edited content, photos and interactive part labels. The offline source rebuild was byte-identical. Physical devices, screen readers and other browser engines were not tested.

## Delivery

`CompoLearn-build.zip` contains the 34 build files. `CompoLearn-artwork.zip` contains 14 SVG and PNG pairs, the font, license and credits. Each ZIP passed its integrity check and every member matched the corresponding build file by SHA-256. The saved backups and reference materials are outside the distribution packages. The original input in `source` is for rebuilding only.

The verified project is under `~/Prototypes/CompoLearn-20261209`. Google Drive returned an authentication error and its mounted build folder still returned an I/O error at delivery. Cloud synchronization is pending. Compare the remote versions with the saved backups before replacing them.

## Evidence

See `delivered-native.json`, `native-checks.json`, `pixel-audit.json`, `presenter.json`, `web-layout.json`, the per-filename regression and interaction reports, `media.json` and `artwork.json`. The `native` and `html` folders hold the rendered specimens. Run `sha256sum -c evidence/atlas-20261215/SHA256SUMS` from the local project directory to check the delivered files and packages.
