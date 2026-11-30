---
version: 1
slug: "index-html"
primary_target: "index.html"
related_targets: []
---

# Surface Brief: index.html

- **Scope & Mode:** `operate` — 考研政治《中国近现代史纲要》全端时间轴交互背诵工作台（纯静态单文件 `index.html`，支持 GitHub Pages 与本地离线运行）。
- **Audience & Job:** 考研备考生在电脑桌面、iPad 平板及手机端，通过「沿年份找事件、沿事件找阶段、沿阶段推结论」，并以「1949 新中国成立」为中心枢轴向前（1840—1949）与向后（1949—2022）推演背诵全图 4,871 字史纲知识。
- **Chosen Sketch Reference:** `.impeccable/mocks/decision/assigned.html`（已由用户在方向选择中锁定）。

## Direction contract

THESIS: Rejects the static oversized 2200×2200 poster and generic flashcard lists by anchoring 1840–2022 history around the 1949 PRC Founding central chronological pivot (pushing backward 1840–1949 and forward 1949–2022), pairing the continuous chronological spine as primary text with the 32 key conferences as a synchronized marginalia apparatus.

OWN-WORLD: Critical Edition & Marginalia Apparatus — deep navy structural chrome (`#173253`) for pre-1949 chrome, cobalt accent (`#1D5BD6`) for post-1949 axis and active focus, restrained crimson stamp (`#B93829`) reserved strictly for the 1949 central pivot coordinate and critical turning points, cool-white text sheet (`#FAFBFD`), ice-slate marginalia column (`#EFF4F9`), emerald mastered seal (`#15803D`) and amber vague state (`#B45309`), ruled strictly by 1px hairline dividers, tabular monospace year numerals (`tabular-nums`), and zero drop-shadow card stacking.

STORY: On opening, the learner immediately sees the interactive 1840 ◀ [1949] ▶ 2022 chronological ruler bar and the continuous timeline spine without scrolling past a decorative hero, switches freely between full axis, backward pre-1949 deduction (1949→1840 or 1840→1949), forward post-1949 deduction (1949→2022), and relative-to-1949 year offsets (`-30年` / `+29年`), toggles cloze masks across years/events/decisions/meanings/logic, clicks any event to lock its paired conference marginalia into focus (or opens it inline on phones), drills weak items via chronological, reverse-from-1949, forward-from-1949, or shuffled flashcards, and syncs mastery across desktop, iPad, and phone.

FIRST VIEWPORT: Compact `#173253` header bar (title, mainline, 3-mode view switch: 时间轴精背 / 政策链与专题防混 / 抽认卡突击, `/` search input, progress chip, sync button) above a visual `1840 ◀ [1949 新中国成立] ▶ 2022` epoch ruler & collapsible cloze-mask bar; below sits the three-column apparatus on desktop (244px pre/post-1949 stage rail with mastery bars, fluid center continuous 2px spine with year tick marks, `1840—1911` exploration, `1927—1937` horizontal turning band, `1949` central pivot landmark band, and stage logic boxes, 400px synchronized 32-conference marginalia rail), collapsing cleanly to 2 columns on iPad and a single touch-first timeline with inline expandable conference notes on phones.

FORM: 学术校勘与旁注工作台（Critical Edition & Marginalia），候选列表第 6 位，seed:3c492036204ef17b

FINISH: unreviewed and undocumented is unfinished; this build ends with the finish review, the verdict, DESIGN.md, and every shipping raster carrying its provenance
