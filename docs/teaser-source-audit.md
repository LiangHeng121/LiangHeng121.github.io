# Teaser source audit — 2026-12-08

This pass is local-preview only. Existing HumDex and ViTacFormer framing is unchanged.
All new MP4s are silent, 768×432, H.264/yuv420p, fast-start, and loaded near the viewport.
Grid panels keep their own proportions with individually reviewed crops and no added gutters. Short panels freeze at their
last frame until the longest one ends; the single composited video then loops together.
Original figures remain in `images/` for later reuse.

Latest approved update: DMA uses all six complete official hero-reel takes in a
3×2 grid (drive nail, pull nail, screwdriver, light bulb, spray bottle, T-wrench).
Sources are `https://dexmimicanything.github.io/media/reel/` with filenames
`hammer_drive_nail`, `hammer_pull_nail`, `screwdriver_tighten`, `lightbulb_install`,
`spray_bottle_water`, and `t_wrench_tighten` (`.mp4`). Original durations are
16.7, 26.0, 36.2, 53.7, 37.7, and 34.2 seconds; the grid loops at 53.708 s.
Each panel is independently cropped to fill its cell, without time trimming.
Shorter panels freeze at their last frame. The old four-panel asset is retained.

WE-Dream's L1 Background panel (middle row, center) now uses the verified dark
room eggplant-to-transparent-box clip `1A0cNH5mk4Q0aGpzzk2-B83l6FYv_pgrY`
from the official project's `assets/media/hd1080/` directory, replacing the
daytime outdoor pick-and-place clip. L1 order remains Position / Background /
Object, and the whole-grid loop stays 49 seconds.

| Paper | Source and selection | Result |
| --- | --- | --- |
| WE-Dream | Retained the other eight clips and replaced L1 Object clip `1-3S8YYjZ0_imamr7krqrBx0OlvdZ_-VW` (62.17 s) with official project clip `1kjUH8ifiIQBKAMAzi2xu2NLP50AHp8ZT` (41.08 s), a complete new-object shoe/slipper task. | ID/L1/L2 still have three clips each. L1 left-to-right order is Position, Background, Object (second and third exchanged at user request). Whole-grid cycle reduced from 62.67 s to 49 s; original playback speed, freeze-at-end behavior, framing, and CSS corner labels retained. |
| Imagine2Act | Local `科研/imagine2act/素材/视频素材/真机/`: `loop_001_20250911_095313`, `loop_002_20250822_183858`, `loop_002_20250911_234642`, `loop_007_20250911_213638`, `loop_002_20250908_205337`, `微信视频2025-09-23_123740_387`. Corroborated against the local video ZIP and research-award deck. | All six demo files, full source durations and timing, 3×2. Individual edge crops; no added whitespace. 4.42 s / 0.29 MB. |
| RwoR | `科研/rwor/camera_ready/RwoR.pptx`, slide 15 execution panels: image83,85,87,89,21,98. Corresponding public project `videos/execu` clips also checked. | Six downstream robot executions only: wiping, unplugging, microwave closing, drawer opening, bowl stacking, pouring. No upstream hand/generated-data panels. 3×2, 12.5 s / 0.41 MB. Fisheye borders belong to the source recordings. |
| 3DS-VLA | Local `科研/3ds-vla/rlbench video/videos/`: pour_1.mp4, charger_1.mov, open_drawer_1.mov, stack_1.mov, water_1.mov, napkin_1.mov. Eight distinct local tasks were found; six selected for a readable grid. | Six complete real-world demo clips, 3×2. Individual edge crops; no added whitespace. 15.46 s / 0.62 MB. |
| Spatial-UMI-Dream | [Official project page](https://weiduoyuan.com/spatial-umi-dream/), `assets/real/`: Pick-and-Place, Bimanual Handover, Scan-and-Place, Pack-and-Close, Handover-and-Pour, Table Wiping. | All six real-world demos, two columns × three rows. Crop each source to full width and 60% height starting at 27% height, removing upper wall while keeping the workspace. 33.63 s / 1.00 MB. |
| SIMPLE A | [Songlin Wei's homepage](https://songlin.github.io/), `/tn/images/simple.webp`: animated WebP, 436×246, 164 frames at 100 ms/frame. | 16.4 s single-task reference; converted to MP4 without changing timing. Local comparison page only. |
| SIMPLE B | [Official project page](https://psi-lab.ai/SIMPLE/), `assets/SIMPLE_VIDEO_1080p_web_cut.mp4`. Clips: 4.4–6.7, 7.7–8.7, 10.4–13.6, 26.7–27.9 seconds. Avoided transition frames and title cards. | Custom four-scene grid, approximately 3.21 s. Current local homepage choice; A/B comparison also retained. These are short excerpts, not full task executions. Source edit speed preserved, no real-time speed claim. |
| CrayonRobo | [Official project page](https://sites.google.com/view/crayonrobo), Tasks Execution Demonstration / web-video2.mp4, public Drive ID `1SH1d5jsakM6UqcMmbTJOmy2jc3eDZKaQ`. Execution crops (370×370, y=602): place x=82 and move x=560 at 12–33 s; rotate x=1256 at 26.5–33 s; pick x=214 at 40–54.3 s; push x=774 and pull x=1318 at 48.75–54.25 s. | Six actual robot executions, 3×2; no static prompt row. Whitespace and slide titles removed; source panels cropped individually. 21 s / 0.53 MB. |
| MoLe-VLA | [Project page](https://sites.google.com/view/mole-vla), official GitHub repository, [first author's homepage](https://rongyu.me/). Public video downloads returned HTTP 404. Expanded local search: research/download filenames, Spotlight, and slide text plus media relationships in research/download PPTX files. Local CV videos inspected as well. Only paper/acceptance files and static paper-summary slides could be attributed to MoLe-VLA. | Keep full static figure with white padding. No verified local demo found in the searched locations; this does not establish that no copy exists elsewhere. |
| 3DWG | Checked paper/publication sources and local decks; no clearly attributable, useful animated demonstration found. | Keep full static figure with white padding. |
| SC-VLA | Checked arXiv v2, available local decks, and related author pages/search. Did not find a verified demo source; similar-title papers were excluded. | Keep full static figure with white padding. |

## Reproduction

`scripts/build-gallery-teasers.py` accepts a JSON array with `name`, `cols`, `rows`,
optional `row_labels`, `fit` (contain or cover), and `clips`. Each clip has `path` plus optional `start`,
`duration`, `fit` override, and a source-specific `filter`. Spatial-UMI-Dream uses
a workspace crop; CrayonRobo extracts execution panels from the presentation video.
Use extracted source media in a temporary directory, never add entire private decks
or raw research folders to the repository.

PPTX files were inspected as ZIP packages, including slide text and media relationships.
No original slide decks were edited. The local comparison is rebuilt separately from
the production homepage and is not a request to publish either variant.
