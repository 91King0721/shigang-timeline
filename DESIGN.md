---
name: "中国近现代史纲要 · 1949中心时间轴背诵工作台"
description: "以1949年新中国成立为全轴中心枢轴的《中国近现代史纲要》全端校勘旁注式背诵工作台设计系统"
colors:
  chrome-navy: "#173253"
  chrome-navy-deep: "#10243D"
  chrome-navy-border: "#274A74"
  chrome-navy-text: "#CBD9EA"
  accent-cobalt: "#1D5BD6"
  accent-cobalt-hover: "#1749B0"
  accent-cobalt-soft: "#E5EEFC"
  pivot-crimson: "#B93829"
  pivot-crimson-soft: "#FDECEB"
  pivot-crimson-border: "#EAB8B2"
  state-mastered: "#15803D"
  state-mastered-bg: "#DCFCE7"
  state-mastered-border: "#9ED8B3"
  state-vague: "#B45309"
  state-vague-bg: "#FEF3C7"
  state-vague-border: "#E8C97E"
  state-unseen-bg: "#F1F5FA"
  state-unseen-border: "#C7D4E5"
  stage-early: "#9A4D16"
  stage-soc: "#0F766E"
  stage-exp: "#6D28D9"
  bg-app: "#FAFBFD"
  bg-surface: "#FFFFFF"
  bg-rail: "#F3F6FA"
  bg-marginalia: "#EFF4F9"
  bg-hover: "#E9F0F8"
  bg-focus: "#EDF3FF"
  ink-primary: "#152238"
  ink-secondary: "#3E5471"
  ink-muted: "#526B8A"
  border-hairline: "#D4DFEC"
  border-strong: "#B6C8DF"
typography:
  display:
    fontFamily: '-apple-system, BlinkMacSystemFont, "PingFang SC", "Hiragino Sans GB", "Microsoft YaHei", "Noto Sans SC", sans-serif'
    fontSize: "24px"
    fontWeight: 700
    lineHeight: 1.45
    letterSpacing: "0em"
  headline:
    fontFamily: '-apple-system, BlinkMacSystemFont, "PingFang SC", "Hiragino Sans GB", "Microsoft YaHei", "Noto Sans SC", sans-serif'
    fontSize: "18px"
    fontWeight: 700
    lineHeight: 1.4
    letterSpacing: "0.01em"
  title:
    fontFamily: '-apple-system, BlinkMacSystemFont, "PingFang SC", "Hiragino Sans GB", "Microsoft YaHei", "Noto Sans SC", sans-serif'
    fontSize: "15px"
    fontWeight: 700
    lineHeight: 1.45
    letterSpacing: "0em"
  body:
    fontFamily: '-apple-system, BlinkMacSystemFont, "PingFang SC", "Hiragino Sans GB", "Microsoft YaHei", "Noto Sans SC", sans-serif'
    fontSize: "14px"
    fontWeight: 400
    lineHeight: 1.6
    letterSpacing: "0em"
  label:
    fontFamily: '-apple-system, BlinkMacSystemFont, "PingFang SC", "Hiragino Sans GB", "Microsoft YaHei", "Noto Sans SC", sans-serif'
    fontSize: "12px"
    fontWeight: 600
    lineHeight: 1.4
    letterSpacing: "0.01em"
  mono-year:
    fontFamily: 'ui-monospace, "SF Mono", Menlo, Consolas, "Liberation Mono", monospace'
    fontSize: "19px"
    fontWeight: 700
    lineHeight: 1.25
    letterSpacing: "0em"
    fontFeature: '"tnum"'
rounded:
  xs: "3px"
  sm: "4px"
  control: "6px"
  md: "8px"
  lg: "12px"
  pill: "999px"
spacing:
  2xs: "4px"
  xs: "6px"
  sm: "8px"
  md: "12px"
  lg: "16px"
  xl: "20px"
  2xl: "24px"
components:
  button-primary:
    backgroundColor: "{colors.accent-cobalt}"
    textColor: "{colors.bg-surface}"
    typography: "{typography.label}"
    rounded: "{rounded.sm}"
    padding: "8px 14px"
    height: "36px"
  button-primary-hover:
    backgroundColor: "{colors.accent-cobalt-hover}"
  button-secondary:
    backgroundColor: "{colors.bg-surface}"
    textColor: "{colors.ink-primary}"
    typography: "{typography.label}"
    rounded: "{rounded.sm}"
    padding: "8px 14px"
    height: "36px"
  button-secondary-hover:
    backgroundColor: "{colors.bg-hover}"
  button-pivot:
    backgroundColor: "{colors.pivot-crimson}"
    textColor: "{colors.bg-surface}"
    typography: "{typography.label}"
    rounded: "{rounded.sm}"
    padding: "4px 10px"
  input-search:
    backgroundColor: "{colors.chrome-navy-deep}"
    textColor: "{colors.bg-surface}"
    typography: "{typography.body}"
    rounded: "{rounded.sm}"
    padding: "0 28px 0 32px"
    height: "34px"
    width: "210px"
  nav-mode-tabs:
    backgroundColor: "{colors.chrome-navy-deep}"
    textColor: "{colors.chrome-navy-text}"
    typography: "{typography.label}"
    rounded: "{rounded.md}"
    padding: "3px"
  nav-mode-tab-active:
    backgroundColor: "{colors.accent-cobalt}"
    textColor: "{colors.bg-surface}"
    rounded: "{rounded.control}"
    padding: "6px 12px"
    height: "34px"
  chip-cloze-toggle:
    backgroundColor: "{colors.bg-surface}"
    textColor: "{colors.ink-primary}"
    typography: "{typography.label}"
    rounded: "{rounded.sm}"
    padding: "4px 10px"
    height: "30px"
  chip-cloze-toggle-active:
    backgroundColor: "{colors.chrome-navy}"
    textColor: "{colors.bg-surface}"
  chip-mastery-group:
    backgroundColor: "{colors.bg-surface}"
    textColor: "{colors.ink-muted}"
    typography: "{typography.label}"
    rounded: "{rounded.sm}"
    padding: "4px 8px"
    height: "28px"
  chip-mastery-mastered:
    backgroundColor: "{colors.state-mastered-bg}"
    textColor: "{colors.state-mastered}"
  chip-mastery-vague:
    backgroundColor: "{colors.state-vague-bg}"
    textColor: "{colors.state-vague}"
  card-timeline-row:
    backgroundColor: "{colors.bg-surface}"
    textColor: "{colors.ink-primary}"
    typography: "{typography.body}"
    padding: "12px 14px"
  card-timeline-row-active:
    backgroundColor: "{colors.bg-focus}"
  card-marginalia-meeting:
    backgroundColor: "{colors.bg-surface}"
    textColor: "{colors.ink-primary}"
    typography: "{typography.body}"
    rounded: "{rounded.sm}"
    padding: "11px 12px"
  card-marginalia-meeting-active:
    backgroundColor: "{colors.bg-focus}"
    padding: "10px 11px"
  card-pivot-1949:
    backgroundColor: "{colors.pivot-crimson-soft}"
    textColor: "{colors.pivot-crimson}"
    typography: "{typography.headline}"
    rounded: "{rounded.md}"
    padding: "14px 16px"
  card-flashcard:
    backgroundColor: "{colors.bg-surface}"
    textColor: "{colors.ink-primary}"
    typography: "{typography.display}"
    rounded: "{rounded.lg}"
    padding: "26px 28px"
---

# Design System: 中国近现代史纲要 · 1949中心时间轴背诵工作台

## Overview

**Creative North Star: "1949枢轴校勘与旁注工作台"**

本设计系统专为高信息密度、强时序关联的历史背诵场景打造，借鉴学术校勘本（Critical Edition）与双栏旁注（Marginalia）的版式秩序，将长达 1840—2022 年的 10 个历史阶段、52 个主轴事件与 32 场重要会议拆解为「主轴正文 + 同步旁注」的精密学习仪器。整体拒绝花哨营销 Hero 与层叠投影卡片，首屏即呈现 `1840 ◀ 1949 ▶ 2022` 年代坐标标尺、挖空自测条与三栏校勘工作区。

系统以色彩冷暖和 1px 细线构建清晰的认知坐标：冷色调海军蓝（#173253）统治顶部工具栏与 1840—1949 建国前脊线，钴蓝（#1D5BD6）标定 1949—2022 建国后轴线与当前选中焦点，朱红（#B93829）则被严格克制地保留给「1949 新中国成立」基准零点坐标及重大历史转折节点，使考生在任何设备上都能一眼定位「以 1949 为中点向前倒推、向后顺推」的历史脉络。

**Key Characteristics:**
- **学术校勘版式密度**：全站静止态容器采用 0 投影设计，依靠 1px 冷灰细线（#D4DFEC / #B6C8DF）与四级浅冷灰底色（#FAFBFD → #FFFFFF → #F3F6FA → #EFF4F9）切分导航轨、主时间轴与旁注栏。
- **1949 红蓝双极坐标轴**：1840—1949（#173253）与 1949—2022（#1D5BD6）形成冷色调连续时序对比，1949 基准坐标与土地革命转折序列采用朱红（#B93829）高优先级破局。
- **等宽对齐的年代精度**：所有年份、距 1949 年差、进度计数均强制使用等宽数字（`tabular-nums`），确保 52 个年份节点在垂直脊线上严丝合缝。
- **零外部依赖的双环境韧性**：原生系统无衬线体与等宽字体栈配合内联 SVG 矢量图标（16×16px），保障 GitHub Pages 线上访问与本地离线双击打开均可秒级呈现且高对比易读。
- **全端触控与键鼠对等**：桌面端三栏联动支持全键盘快捷键；平板端（768px—1179px）与手机端（≤767px）所有可交互按钮及熟练度药丸统一抬升至 ≥44px 触控热区并适配安全区。

## Colors

整体色彩采用高对比度冷色调纸面工作区配以功能语义色：以深海军蓝与高纯度钴蓝承担结构与交互主轴，朱红专用于 1949 枢轴与纠错警示，祖母绿与琥珀金承担主动回忆的熟练度反馈。

### Primary
- **深海军蓝结构主色 (chrome-navy)** (`#173253`): 用于顶部粘性应用栏背景、1840—1949 建国前时间脊线（`--stage-pre`）、挖空遮罩未揭示块（`.cloze-mask`）、激活态时代芯片及全局提示条（`.toast`）。搭配深槽底色 `chrome-navy-deep` (`#10243D`) 用于顶栏模式切换槽与搜索输入框底色，边框 `chrome-navy-border` (`#274A74`) 与浅银蓝次级字色 `chrome-navy-text` (`#CBD9EA`) 维持暗底上的清晰层级。
- **学术钴蓝交互主色 (accent-cobalt)** (`#1D5BD6`): 用于 1949—2022 建国后时间脊线（`--stage-post`）、激活态模式页签、主行动按钮（`.primary-btn`、`.flash-reveal-btn`）、政策链激活步进节点及全站 `:focus-visible` 焦点轮廓；悬停态沉降为 `accent-cobalt-hover` (`#1749B0`)，浅底态 `accent-cobalt-soft` (`#E5EEFC`) 用于建国后年差角标、时间轴旁注锚点按钮与挖空揭示后底色。

### Secondary
- **1949 枢轴朱红 (pivot-crimson)** (`#B93829`): 系统最克制的高优先级语义强调色，专用于「1949 新中国成立」坐标 0 年标尺按钮与枢轴分隔带、土地革命（1927—1937）横向转折轴（`--stage-land`）、早期探索失败主因结论、抽认卡「没记住」按钮及清空进度危险按钮；配合浅红洗底 `pivot-crimson-soft` (`#FDECEB`) 与朱红细边 `pivot-crimson-border` (`#EAB8B2`) 构建低刺眼度的警示区块。

### Tertiary
- **已掌握祖母绿 (state-mastered)** (`#15803D`): 标记「已掌握」状态，用于熟练度三态按钮激活态、顶栏总进度徽标、阶段导航栏进度条填充及解放战争时期（`--stage-lib`）阶段标识，配以 `state-mastered-bg` (`#DCFCE7`) 与 `state-mastered-border` (`#9ED8B3`)。
- **模糊琥珀金 (state-vague)** (`#B45309`): 标记「模糊」待巩固状态与抽认卡「有点模糊」按钮，同时担任全面抗战时期（`--stage-war`）阶段标识色，配以 `state-vague-bg` (`#FEF3C7`) 与 `state-vague-border` (`#E8C97E`)。
- **未背冷灰状态 (state-unseen-bg / state-unseen-border)** (`#F1F5FA` / `#C7D4E5`): 用于进度统计弹窗中「未背」待背诵计数卡片，保持客观中立的未激活感。
- **时期辅助色相 (stage-early / stage-soc / stage-exp)**: 除共用主副色外的三个独立历史阶段标识点与头栏底边框色，分别为近代前夜与早期探索赭铜色 `stage-early` (`#9A4D16`)、社会主义革命深青色 `stage-soc` (`#0F766E`) 与社会主义建设探索靛紫色 `stage-exp` (`#6D28D9`)，仅用于阶段圆点、年份跨度字与 2px 阶段头栏底线。

### Neutral
- **四级纸面与工作区背景**: 全局冷纸画布 `bg-app` (`#FAFBFD`)；卡片、时间轴正文块与旁注卡片纯白纸面 `bg-surface` (`#FFFFFF`)；左侧阶段导航轨、总钥匙展开区与次级容器底色 `bg-rail` (`#F3F6FA`)；二级控制栏、右侧旁注栏与阶段结论推演框冰板岩底色 `bg-marginalia` (`#EFF4F9`)；交互悬停态 `bg-hover` (`#E9F0F8`) 与选中行/会议聚焦淡蓝洗底 `bg-focus` (`#EDF3FF`)。
- **三级冷墨文字层级**: 主标题与史实正文墨色 `ink-primary` (`#152238`)；副标题、阶段说明与控件次级文字 `ink-secondary` (`#3E5471`)；年代跨度、箭头符号与默认态熟练度标签 `ink-muted` (`#526B8A`)。
- **双级冷灰细线**: 默认分割线与静止态容器描边 `border-hairline` (`#D4DFEC`)；交互控件、阶段头栏与卡片边界加强描边 `border-strong` (`#B6C8DF`)。

**The 1949 Crimson Pivot Rule.** 朱红色（#B93829）在时间轴视图中必须严格限定于 1949 基准坐标、1927—1937 转折序列与历史失败总结等关键锚点，不可用作常规按钮或普通阶段高亮，从而保证其在长轴扫描时的绝对稀缺性与坐标引导力。

**The Two-Pole Axis Rule.** 建国前（1840—1949）与建国后（1949—2022）分别锁定深海军蓝（#173253）与学术钴蓝（#1D5BD6）两极主色，标尺刻度、阶段胶囊、时间脊线及年差角标须严格遵循时代归属，不得跨时代混用。

## Typography

**Display Font:** 系统原生无衬线中文栈 `-apple-system, BlinkMacSystemFont, "PingFang SC", "Hiragino Sans GB", "Microsoft YaHei", "Noto Sans SC", sans-serif`（零外链本地离线可用）
**Body Font:** 同上（全站汉字正文与界面控件共用同一无衬线家族，依靠字号、字重与行高建立秩序）
**Label/Mono Font:** 系统等宽字体栈 `ui-monospace, "SF Mono", Menlo, Consolas, "Liberation Mono", monospace`，配合 `font-variant-numeric: tabular-nums`（`.tabular`）

**Character:** 字体搭配追求「冷静克制的字典级校勘感」——汉字正文采用系统高清晰度无衬线字体保证 4,871 字史纲结论长时间阅读不疲劳，所有年代坐标、距 1949 年差与进度计数则切换至等宽数字字体，形成严谨的学术坐标对齐感。

### Hierarchy
- **Display** (`700` 字重, `24px`, `1.45` 行高, `0em` 字距): 仅用于「抽认卡突击」视图的核心题干（`.flash-prompt`，移动端收紧至 `19px`）；当卡片以年份发问时，内部 `.year-big` 使用等宽体并放大至 `38px`（移动端 `32px`，行高 `1.2`）作为绝对视觉中心。
- **Headline** (`700` 字重, `18px`, `1.4` 行高, `0.01em` 字距): 用于顶栏品牌标题（`.brand-title`）、各历史阶段头栏标题（`.stage-title`）与专题防混卡片标题（`.section-box-head h2`）；`1949` 枢轴主标题（`.pivot-title`）字号 `17px`、字重 `800` 强化基准分量。
- **Title** (`700` 字重, `15px`, `1.45` 行高): 用于右侧旁注栏标题（`.marginalia-head h2`）、时间轴核心事件文本（`.event-title`，`15px` / `500` 字重 / `1.55` 行高）、会议旁注按钮标题（`.mtg-name-btn`，`14px` / `700`）与阶段结论推演框标题（`.logic-title`，`14px` / `700`）。
- **Body** (`400` 字重, `14px`, `1.6` 行高): 作为文档基础行高（`body { line-height: 1.6 }`），承接近代探索条文（`14.5px`）、总钥匙卡片（`14px`）、会议「提出/决定」与「定位/意义」详注（`13px` / `1.55`）及阶段逻辑条款（`13.5px` / `1.55`）。
- **Label** (`600` 字重, `12px`, `1.4` 行高, `0.01em` 字距): 用于全局控制栏按钮（`.seg-btn`、`.cloze-toggle`、`.mini-btn`）、阶段导航标签、模式切换页签（`13px`）以及熟练度三态小按钮（桌面 `11px`，平板/手机 `12px`）。
- **Mono-Year** (`700` 字重, `19px`, `1.25` 行高, `tabular-nums`): 专用于时间轴主节点年份（`.year-num`），以及转折节点年份（`17px`）、年差角标与标尺刻度（`11px`）、阶段年代跨度（`13px`）与快捷键徽标（`11px`）。

**The Tabular Chronology Rule.** 凡涉及四位年份（如 `1949`）、年代区间（如 `1927—1937`）、距 1949 年差（`-30年` / `+29年`）与题数进度比，必须启用等宽字体栈与 `font-variant-numeric: tabular-nums`，确保纵列扫描与状态更新时数字绝不左右抖动。

## Layout

整体工作台采用最大宽度 `1600px` 的流式容器体系（`.header-main`、`.sub-controls-inner`、`.main-shell`），通过双断点（`1179px` 与 `767px`）精准适配桌面、iPad 平板与手机三端。间距体系以 `4px` 为基准模数（常用 `4px / 6px / 8px / 12px / 16px / 20px / 24px`），并穿插 `10px / 14px` 的紧凑行内距以容纳高密度史实条目。

- **桌面端三栏校勘工作台（≥1180px）**：顶栏（`--header-h: 56px`）与年代标尺/挖空二级控制条双层粘性吸顶；下方 `.apparatus-grid` 采用 `268px minmax(500px, 1fr) 400px` 三栏网格：
  - **左栏阶段导航轨（`268px`）**：粘性定位，以 `4px` 紧凑间距纵向排列 10 个阶段与 `2px` 掌握度细条，居中嵌入「◆ 1949 新中国成立 · 总枢轴」跳转标签与「全图总钥匙」微卡，右侧以 `1px solid #D4DFEC` 分隔。
  - **中栏连续时间脊线（自适应 `minmax(500px, 1fr)`）**：内边距 `16px 24px 72px`，内置口诀横幅、阶段块（`margin-bottom: 28px`）与贯穿各事件行的连续 `2px` 垂直脊线（`padding-left: 34px`，脊线位于 `left: 20px`）。标准事件行采用 `98px 1fr auto` 三列布局（年份坐标 / 事件正文与会议锚点 / 熟练度三态按钮）；土地革命（1927—1937）采用 4 列横向转折网格（`repeat(4, minmax(0, 1fr))`，`gap: 8px`）。
  - **右栏同步旁注轨（`400px`）**：粘性定位，采用 `#EFF4F9` 冰板岩背景承载 32 场重要会议分组卡片，点击任意事件行即可同步高亮并平滑滚动锁定对应会议旁注。
- **平板端双栏对照（768px—1179px）**：`.sub-controls` 取消粘性吸顶以释放纵向阅读视野；顶栏切换为双行网格（模式页签占满第 3 序整行）；隐藏左侧 268px 导航轨，在顶部展开横向滚动 `.mobile-stage-strip` 阶段胶囊条；网格收敛为 `minmax(400px, 1fr) 336px` 双栏，土地革命转折网格转为 2 列（`repeat(2, minmax(0, 1fr))`）。
- **手机端单栏触控优先（≤767px）**：网格坍缩为单列 `1fr`，隐藏右侧旁注栏，改为事件行内原地展开 `.inline-mtg-drawer` 及右上角/控制栏触发的全屏滑出抽屉 `.drawer-sheet`（最大宽度 `500px`）；挖空控制区默认折叠为紧凑单行（`.cloze-bar-compact-head`）保证时间轴首屏直出；时间轴脊线内边距收窄至 `24px`（脊线 `left: 12px`），事件行转为垂直堆叠单列，`year-cell` 转为横向同行排列；安全区底部增加 `env(safe-area-inset-bottom)` 留白。
- **专题防混与抽认卡视图**：政策链与专题综合视图（`.synthesis-wrap`）限制最大宽度 `1280px`（`padding: 20px 24px 64px`），两列网格在 `≤1179px` 下转为单列；抽认卡视图（`.flash-wrap`）限制最大宽度 `860px` 居中专注呈现。

**The Touch-Floor 44px Rule.** 在 `≤1179px` 平板与 `≤767px` 手机断点下，所有可点击控件（模式页签、标尺刻度、推演按钮、挖空开关、熟练度三态按钮、内联会议展开按钮与抽认卡操作区）必须强制执行 `min-height: 44px`（抽认卡揭示与评分按钮达 `46px–48px`），确保单手拇指误触率为零。

## Elevation & Depth

本系统采用「静止态绝对扁平 + 瞬态浮层轻阴影」的层级策略。核心背诵工作区的全部三栏骨架、阶段卡、事件行、旁注卡片与抽认卡均不使用 `box-shadow`，深度秩序完全依托底色微阶差（#FAFBFD 画布 → #FFFFFF 纸面 → #EFF4F9 旁注栏）与 `1px` 细线（#D4DFEC / #B6C8DF）表达；激活态通过边框加粗至 `2px` 钴蓝或朱红与局部洗底色（#EDF3FF / #FDECEB）传达焦点，并辅以 `0.45s cubic-bezier(0.16, 1, 0.3, 1)` 的 `pulseFocus` 闪烁动画确认跳转落点。

### Shadow Vocabulary
- **Search Overlay** (`box-shadow: 0 12px 32px rgba(0, 0, 0, 0.16)`): 仅用于顶部全局搜索下拉浮层（`.search-overlay`，`z-index: 60`），将其从粘性控制条下方清晰剥离。
- **Node Quiz Slide-over Drawer** (`box-shadow: -12px 0 36px rgba(0, 0, 0, 0.22)`): 仅用于右侧滑出的节点与会议真题测验抽屉（`.quiz-drawer-sheet`，`z-index: 75`）。
- **Sync Modal Dialog** (`box-shadow: 0 20px 44px rgba(0, 0, 0, 0.28)`): 仅用于进度统计、导入导出与 GitHub 私密同步原生 `<dialog>` 模态框（`dialog.sync-dialog`），并配以 `rgba(10, 22, 38, 0.56)` 半透明遮罩。
- **Feedback Toast** (`box-shadow: 0 8px 20px rgba(0, 0, 0, 0.26)`): 仅用于底部居中的操作反馈提示胶囊（`.toast`，`z-index: 95`）。

**The Flat-By-Default Hairline Rule.** 工作区内的卡片、时间轴条目、旁注面板与抽认卡在静止态与悬停态下严禁使用 `box-shadow`，必须以 `1px solid #D4DFEC`（或加强边 `#B6C8DF`）与 `2px` 激活描边界定边界。

## Shapes

系统造型语言遵循克制的直角小圆角规范，凸显「卡片纸张与学术目录索引」的利落边界，避免过度圆润带来的浮夸感：

- **微标签与坐标芯片（`3px`）**：年差角标（`.offset-tag`）、标尺刻度（`.ruler-tick`）、顶栏进度徽标（`.hdr-progress-pill`）、行内挖空遮罩（`.cloze-mask`）、时期胶囊与快捷键提示（`.kbd-chip`）统一使用锐利 `3px` 圆角，契合等宽数字的精算质感。
- **基础交互控件与内嵌卡片（`4px`, `--radius-sm`）**：所有标准按钮（`.primary-btn`、`.secondary-btn`、`.danger-btn`、`.seg-btn`、`.cloze-toggle`、`.mastery-btn`）、搜索框、阶段导航项、旁注会议卡（`.mtg-card`）、逻辑条款项（`.logic-item`）与政策链步进按钮统一采用 `4px` 圆角。
- **容器与区段卡片（`8px`, `--radius-md`）**：标尺外框（`.epoch-ruler`）、总览口诀条（`.overview-strip`）、1949 枢轴分隔带（`.pivot-1949-band`）、专题框（`.section-box`）、模式切换容器（`.mode-tabs`，内部 `.mode-tab` 为 `6px`）与底部提示条使用 `8px` 圆角；阶段头栏顶部（`8px 8px 0 0`）与底栏结论框底部（`0 0 8px 8px`）精准拼合为完整阶段盒体。
- **大尺寸焦点表面（`12px`, `--radius-lg`）**：仅抽认卡主卡片（`.flash-card`）与同步模态弹窗（`dialog.sync-dialog`）使用 `12px` 圆角，柔化大面积留白视窗的视觉边角。
- **全圆与胶囊（`50%` / `999px`）**：仅时间脊线节点圆点（`10px` 常规空心/实心圆点、`12px` 1949 朱红实心圆点）、左侧导轨阶段色点（`7px`）采用 `50%` 正圆；移动/平板端横向阶段导航条（`.m-stage-chip`）使用 `999px` 胶囊形以提示可横向滑动。

## Components

所有组件均以轻量过渡动画（`0.12s–0.2s ease`）与清晰 `:focus-visible`（`2px solid #1D5BD6; outline-offset: 2px`）响应操作，并在 `@media (prefers-reduced-motion: reduce)` 下自动归零动画时长。

### Buttons
- **Shape:** 通用操作按钮采用小圆角（`4px`，`--radius-sm`）；抽认卡大按钮采用 `8px`（`--radius-md`）；全站支持高对比 `:focus-visible`。
- **Primary:** 实心钴蓝底配纯白字（`#1D5BD6` / `#FFFFFF`，内边距 `8px 14px`，高度 `36px`），悬停态平滑过渡至深钴蓝（`#1749B0`）；抽认卡「揭示答案」主按钮全宽铺开并抬高至 `48px`。
- **Secondary / Danger / Pivot:** 次级按钮采用纯白底配 `1px solid #B6C8DF` 描边与深墨字（`#152238`），悬停切换为 `#E9F0F8`；危险按钮采用朱红软底 `#FDECEB` 配 `#EAB8B2` 边框与 `#B93829` 字色；1949 枢轴跳转按钮（`.ruler-pivot-btn`）采用实心朱红 `#B93829` 配纯白粗体字（`4px 10px`），悬停加深至 `#9A2B1E`。

### Chips & Interactive Toggles
- **Cloze Toggle & Mask (`.cloze-toggle` / `.cloze-mask`):** 挖空维度开关未激活态为白底 `#FFFFFF` 配 `#B6C8DF` 边框（`4px 10px`，高度 `30px`），激活后转为实心深海军蓝 `#173253` 配白字；行内挖空遮罩块（`.cloze-mask`）以深海军蓝 `#173253` 掩盖原文并浮现「点击回忆」或「••••」提示，点击揭示后转为浅钴蓝底 `#E5EEFC` 配 `#1D5BD6` 边框，允许单条反复切换显隐。
- **Mastery Tri-State Pills (`.mastery-cell` / `.mastery-btn`):** 每条史实、会议、探索与逻辑条款均附带「未背 / 模糊 / 掌握」三联小药丸（`4px 8px`，高度 `28px`，移动端 `44px`）：未背激活为冷灰底 `#F3F6FA`、模糊激活为琥珀底 `#FEF3C7` 配 `#B45309` 文字、掌握激活为祖母绿底 `#DCFCE7` 配 `#15803D` 文字。

### Cards / Containers
- **Corner Style:** 内嵌事件/会议卡片 `4px` 圆角，容器级框体与 1949 枢轴带 `8px` 圆角，抽认卡 `12px` 圆角。
- **Background:** 静止态纯白 `#FFFFFF`，选中高亮态（`.is-active`）切换为浅钴蓝焦点底 `#EDF3FF` 配合 `2px solid #1D5BD6` 边框；1949 枢轴带采用 `#FDECEB` 软红底与 `2px solid #B93829` 外框。
- **Shadow Strategy:** 严格零投影（`box-shadow: none`），遵循 **The Flat-By-Default Hairline Rule**。
- **Internal Padding:** 会议旁注卡 `11px 12px`（激活态减 `1px` 至 `10px 11px` 抵消 `2px` 边框防跳动），时间轴事件行 `12px 14px`，专题框 `18px 20px`，抽认卡 `26px 28px`（手机端 `18px 16px`）。

### Inputs / Fields
- **Style:** 顶栏全局搜索框（`.search-input`）嵌于深海槽 `#10243D` 内，高度 `34px`、圆角 `4px`、边框 `1px solid #274A74`、默认宽 `210px`，内置 `16×16px` SVG 放大镜与清除按钮；下拉框（`.ui-select`）与同步口令文本域（`.sync-textarea`）采用白底配 `1px solid #B6C8DF` 描边。
- **Focus:** 搜索框聚焦时宽度平滑扩展至 `260px`（`0.2s ease`），边框亮化为 `#6096FA`；手机端展开时占满全宽并将字号提升至 `16px` 防止 iOS 自动缩放。

### Navigation
- **Style & States:** 顶栏模式切换器（`.mode-tabs`）以 `--header-deep` 凹槽容纳「时间轴精背 / 政策链防混 / 抽认卡突击 / 真题与错题」四个带 `16×16px` SVG 图标的页签（`34px` 高，`6px` 圆角），其中「真题与错题」页签带当前轮次角标（`一刷`/`二刷`）与活跃错题红点；选中态切换为实心钴蓝；平板端转为 4 列全宽网格、手机端转为 2×2 网格，且最小高度均抬升至 `44px`。顶栏右侧支持三套阅读主题循环切换（`academic` 清爽校勘 / `warm` 护眼宣纸 / `dark` 深夜刷题）及 GitHub 同步状态彩点。
- **Left Stage Rail & Epoch Ruler:** 桌面端左侧 `268px` 阶段导航轨通过 IntersectionObserver 滚动侦测实时联动高亮当前历史阶段，并同步更新上方 `1840 ◀ 1949 ▶ 2022` 标尺刻度激活状态。

### Study Cockpit, Quiz Drawer & Multi-Round Mistake Center
- **备考实战仪表盘与十阶段考频热力带（`.cockpit-card` / `.freq-strip`）：** 时间轴首屏顶部展示当前刷题轮次与正确率、待消灭错题数、轴线背诵掌握度与 GitHub 云同步状态四项关键指标，以及 10 个阶段按 1949 红线分界的真题考频柱状条（绿=本轮对、红=本轮错）。
- **节点/会议真题抽屉与主视图 4（`.quiz-drawer-sheet` / `.quiz-wrap`）：** 所有阶段头栏、探索行、时间轴事件行与 32 场会议卡均挂接真题按钮/年份胶囊，点击弹出右侧滑入抽屉即刻自测、展示高途解析、记录错因笔记或斩杀错题；主视图 4 提供统一筛选器、答题卡矩阵与「一刷/二刷/三刷」多轮对比复盘及阶段/会议错题诊断。

### Timeline Spine, 1949 Pivot & Marginalia Apparatus (Signature)
- **连续脊线与 1949 枢轴带：** 中央 `.spine-list` 通过 `::before` 绘制贯穿整段的 `2px` 垂直脊线，每个 `.timeline-row` 通过伪元素渲染 `10px` 圆形节点与 `9px` 水平刻度线，关联重要会议的行实心填充节点色，1949 年枢轴行放大至 `12px` 朱红实心节点并嵌入「坐标 0 年 · 1949 中华人民共和国成立」双臂推演分隔带（左侧向前 109 年民族独立，右侧向后 73 年国家富强）。
- **同步会议旁注卡（`.mtg-card`）：** 右栏（或移动端行内抽屉）中的 32 场会议卡片固定拆分为「年代+会议名+距1949年差按钮 / 熟练度控制」头部与「**提出/决定：**」「**定位/意义：**」双字段结构，点击时间轴上的「旁注：会议名 →」按钮或直接点击事件行，即触发双向滚动同步与 `pulseFocus` 高亮闪烁。

## Do's and Don'ts

### Do:
- **Do** 严格维持时间轴的绝对静止扁平感，通过 `1px` 细线（`#D4DFEC` / `#B6C8DF`）与冷灰纸面色阶区分主轴与旁注区，仅在激活选中时升级为 `2px` 钴蓝或朱红边框。
- **Do** 对所有四位年份、年代区间、年差坐标（`-30年` / `+29年`）及统计数字应用等宽字体与 `tabular-nums`（`.tabular`），确保纵轴排列齐整。
- **Do** 将朱红（`#B93829`）保留给 1949 中心枢轴、1927—1937 土地革命转折轴、历史失败主因与重置/重刷等关键警示，严格区分于建国前深海军蓝与建国后钴蓝坐标色。
- **Do** 在 `< 1180px` 平板及手机端确保所有交互按钮、标尺刻度、挖空开关与熟练度三态按钮的最小高度不低于 `44px`，并在移动端搜索框采用 `16px` 字号防止页面自动放大。
- **Do** 在激活态加粗边框（如 `.mtg-card.is-active`、`.turning-node.is-active` 由 `1px` 变为 `2px`）时同步将内边距缩减 `1px`，防止卡片切换选中状态时产生布局抖动。
- **Do** 遵循 `@media (prefers-reduced-motion: reduce)` 规范，保留瞬时降级能力，并将界面图标保持为 `16×16px`、`stroke-width: 1.75` 的单色线框内联 SVG。

### Don't:
- **Don't** 为静止态卡片、时间轴事件行、旁注卡片或左右侧栏添加 `box-shadow` 阴影，避免堆砌感破坏学术校勘本的呼吸节奏；投影只允许出现在搜索浮层、模态弹窗与底部 Toast。
- **Don't** 在未满足 1949 基准坐标或重大转折语义的普通按钮、次级标签或常规阶段条目上滥用朱红（`#B93829`），以免稀释 1949 枢轴的视觉权威。
- **Don't** 将建国前（`1840—1949`）与建国后（`1949—2022`）的时代坐标颜色对调或混杂，避免削弱「以 1949 为中点双向推演」的空间记忆锚点。
- **Don't** 引入外部 CDN 字体、外部图标字体包或重型渐变装饰背景，破坏单文件离线双环境即开即用的可靠性与高对比度阅读体验。
- **Don't** 在手机端默认展开冗长的多维挖空控制面板或并排硬挤双栏旁注，必须保持紧凑折叠或行内抽屉展开，让时间轴主脊线首屏即见且零横向溢出。
