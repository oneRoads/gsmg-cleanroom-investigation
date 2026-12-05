# How to publish this package (do NOT run until you approve)

Target repo: `oneRoads/gsmg-cleanroom-investigation` — created 2026-12-05, public. Text files pushed 2026-12-05 (commit `20f28eac`); results table deleted 2026-12-05 (commit `a9f5f7b9`); README fixed 2026-12-05 (commit `67e8f78`).
GitHub account in the application draft: https://github.com/oneRoads
X in the application draft: @164136929Hhh

## Before you publish — checklist

- [ ] Read through `README.md`, `report/`, `results/`, `data/` once: confirm there is no personal info, password, API key, wallet seed, or private key in any file. The puzzle data itself (SalPhaseIon, E06 blob, Bifid streams) is public puzzle material, not private.
- [ ] Choose a license. No license file is included yet on purpose — picking one is a legal choice. Common choices: MIT (permissive) or Apache-2.0. Add the file as `LICENSE` before the first push if you want one.
- [ ] Confirm the repo name and visibility (public, so the Grok for Builders reviewers can see it).
- [ ] Confirm the summary table (.xlsx) and results table (.md) stay LOCAL and are never published — owner decided 2026-12-05; do not add them to the repo.

## Publish steps (on your own computer)

1. On GitHub, create a new public repository named `gsmg-cleanroom-investigation` under `oneRoads`. Do NOT initialise it with a README / .gitignore / license (this package already has a README).
2. Download / copy this whole `gsmg-cleanroom-investigation` folder to your computer.
3. In that folder, run:

```bash
git init
git add .
git commit -m "GSMG cleanroom investigation: M20 baseline, Bifid T570 breakthrough, 2026-12-05 ledger"
git branch -M main
git remote add origin https://github.com/oneRoads/gsmg-cleanroom-investigation.git
git push -u origin main
```

4. Open https://github.com/oneRoads/gsmg-cleanroom-investigation and check the README renders, and the files under `report/`, `results/`, `code/`, `data/`, `notes/` are all there.
5. Only then use this URL as the Project URL in the Grok for Builders application at https://grok.com/builders

## What is in this package

- `README.md` — project说明、M20 基线、2026-12-05 突破、已排除清单、如何复现
- `report/gsmg-investigation-report.html` — M20 cleanroom 报告 (47 KB, sha256 verified on copy)
- `results/gsmg-2026-12-05-results-table.md` + `gsmg-2026-12-05-summary.xlsx` — 当日总表 (12 confirmed / 41 excluded / 10 pad=1 false positives / 6 open) — 本地保存,不要上传到仓库 (2026-12-05 决定)。仓库里的 README 和 `notes/sources.md` 已改成不引用它们。
- `code/T570-work.py` + `T570-start.md` — T570 测试电池
- `data/` — SalPhaseIon.txt (1,075 chars), bifid_dec.txt, bifid_stream_odd_base4.txt, bifid_stream_even256.txt, bifid_stream_even_full.txt, cosmic_duality.txt (E06, 1,344B)
- `notes/2026-hints.md`, `notes/third-door-and-rabbit.md`, `notes/sources.md`, `notes/assets/` — 2026 年三条提示、第三扇门、兔子像素、来源说明

## What was NOT done

- The results table (.md) was pushed then deleted 2026-12-05, and the summary table (.xlsx) was never pushed, per the owner's decision. README was fixed 2026-12-05 (commit `67e8f78`); `notes/sources.md` and this file were corrected the same day and are awaiting push.
- Nothing was pushed to GitHub before 2026-12-05 19:15, no Grok for Builders application was submitted. This package is local only except for the text files already pushed (see above).
- The grok.com/builders form itself could not be inspected yet: the cloud browser was blocked by Cloudflare Turnstile (5 verify attempts reset, 2026-12-05 18:53–19:02). The browser task is paused waiting on you, expires 21:02 JST 2026-12-05.
