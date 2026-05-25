# Deloitte Consulting（德勤咨询风）

> **Source of Truth**：本设计系统基于德勤内部 Timesaver 模板（324 页 · 30 layouts · A4 横版）拆解而来，所有数值均为真实测量值，非推理设定。
> 拆解快照见：`layouts/00-overview-grid.png`

## 1. Visual Theme & Atmosphere

- **关键词**：咨询级 / 数据驱动 / 严谨克制 / 留白呼吸 / 国际范
- **反义词**：可爱、彩色、休闲、Q 萌、信息塞满
- **适用场景**：战略汇报、市场研究、行业洞察、董事会材料、咨询交付物

**核心审美主张（来自 Timesaver 真实分布）**：
- **52% 的页面只是"标题/标题+副标题"** — 留白比塞满高级
- **23% 的页面是"标题+图表"** — deck 的本质是"论点 + 证据"循环
- **深色页占比约 12%** — 不是禁色，是节制使用的重音
- **没有任何圆角** — 直角是咨询语言

## 2. Color Palette（基于真实主题色 XML 抽取）

### 主色（Brand · 来自 Timesaver `theme1.xml`）

| 名称 | Hex | RGB | XML 角色 | 用途 |
|---|---|---|---|---|
| **Deloitte Green** | `#86BC25` | 134,188,37 | accent1 | 主品牌色、CTA、关键数据强调 |
| Deloitte Green 2 | `#43B02A` | 67,176,42 | accent2 | 次绿、Divider 备用 |
| Deloitte Green 3 | `#26890D` | 38,137,13 | accent3 | 深绿、对比、强化 |
| Deloitte Green 4 | `#046A38` | 4,106,56 | accent4 | 最深绿、章节深色 |
| Deloitte Teal | `#0D8390` | 13,131,144 | accent5 | 第二色系（非绿章节）|
| Deloitte Blue | `#007CB0` | 0,124,176 | accent6 | 第三色系、链接强调 |

### 中性色（Neutrals · 真实抽取）

| 名称 | Hex | XML 角色 | 用途 |
|---|---|---|---|
| 主文（不是纯黑！）| `#53565A` | dk2 | **正文/标题主色，德勤标志性深灰**|
| 纯黑 | `#000000` | dk1 | 仅 deck 大标题、表格表头 |
| 弱文 | `#7F7F7F` | folHlink | 出处、注释、次级说明 |
| 分割线/卡片底 | `#D0D0CE` | lt2 | 1px 描边、灰底卡片 |
| 页面底 | `#FFFFFF` | lt1 | 主背景 |

### 强调链接

| 名称 | Hex | XML 角色 | 用途 |
|---|---|---|---|
| 链接蓝 | `#00A3E0` | hlink | 数据图次序列 / 链接 |

### 状态色（中国财经口径）

| 名称 | Hex | 用途 |
|---|---|---|
| 涨 | `#C8102E` | 财经红 |
| 跌 | `#26890D` | 财经绿（复用 accent3）|

**关键原则**：
- **正文绝不用纯黑**，用 `#53565A`（来自 dk2）— 这是德勤识别度的隐藏密码
- 深色版面优先用 `#000000`（章扉/封底），不是用深绿
- **禁色**：腾讯蓝、暖红橙（除状态色）、任何粉色系

## 3. Typography（基于 fontScheme XML）

| 角色 | 字体族 | 字号 | 字重 | 行高 | 字间距 | 用途 |
|---|---|---|---|---|---|---|
| Display | **Calibri** / 思源黑体 | 36-44pt | Light | 1.1 | -0.5px | 封面大标题 |
| H1 | Calibri / 思源黑体 | 28pt | Light/Medium | 1.2 | 0 | 章扉标题 |
| H2 | Calibri / 思源黑体 | 20-22pt | Medium | 1.25 | 0 | 页标题（Title）|
| H3 | Calibri / 思源黑体 | 14-16pt | Regular/Medium | 1.4 | 0 | 副标题（Subtitle）|
| Body | Calibri / 思源黑体 | 11-12pt | Regular | 1.5 | 0 | 正文（信息密度大）|
| Caption | Calibri / 思源黑体 | 9pt | Regular | 1.4 | 0 | 出处/页脚/注释 |
| Number XL | Calibri | 60-72pt | Light | 1.0 | -2px | 关键数据（如 L14 的 "01-06"）|

**真实字体（XML 抽取）**：majorFont = `Calibri` / minorFont = `Calibri`（latin）。
- 中文映射：思源黑体 / 微软雅黑
- 标题尽量用 **Light 字重**（高级冷静），千万不要 Bold
- 正文 11-12pt 是咨询底线，再小不可读

## 4. Spacing & Layout（来自 layouts_geometry.json 真实测量）

### 页面尺寸
- A4 横版：**11.69" × 8.27"**（slidesize 真实值，不是 16:9）
- 安全区：左右页边距 **0.48-0.55"**（约 12-14mm）

### 标题区垂直网格（强制对齐）

| 区域 | y 起点 | 高度 | 用途 |
|---|---|---|---|
| Title (H2) | **0.36-0.39"** | 0.4" | 页标题位 |
| Subtitle (H3) | **0.71-0.79"** | 0.91" | 副标题位（最多 2 行）|
| 内容区起点 | **2.02-2.47"** | — | 主体可用区 |
| 页脚（Footer）| **7.38"** | 0.3" | 出处/页码 |

> 这意味着：**所有页的标题位置、副标题位置、内容起点位置都必须对齐**。这是咨询 deck 翻页时的"骨"。

### 间距阶梯
- **基础单位**：6pt（咨询紧凑型）
- **阶梯**：6 / 12 / 18 / 24 / 36 / 60
- **栅格**：12 列严格栅格

## 5. Layout Library（30 个 Layouts · 6 大类聚类）

> 全部缩略图见 `layouts/` 子目录。频次为 Timesaver 324 页中实际使用次数。

### A. 封面/封底类 Cover & Closing（2 layouts · 22 次）

| Layout | 频次 | 视觉特征 | 使用 |
|---|---|---|---|
| **L01 Title Slide - White** | 5 | 白底 + 绿色圆形人像装饰 + 左下大标题 + 右上 Deloitte logo | deck 封面 |
| **L27 Divider - Dark Blue** | 17 | 深蓝/深炭满版 + 单字白色超大字（如 "Appendix"）| 大章节扉 / 封底 |

### B. 标题类 Title-only & Title+Sub（4 layouts · 217 次 = **52%**）

| Layout | 频次 | 视觉特征 | 使用 |
|---|---|---|---|
| **L08 Title & subtitle** | **153** | 标题 y=0.39" + 副标题 y=0.79" + 大留白 | **全场最高频，默认页** |
| L09 Title Only | 32 | 仅一行标题，整页留白 | 章节金句 |
| L18 Title & subtitle - Black | 25 | 黑底白字版 L08 | 章节强调 |
| L17 Title Only - Black | 7 | 黑底白字版 L09 | 深色金句 |

> **核心洞察**：**德勤近一半的页面只用最简结构**。如果你担心一页内容太空，停下来想想 — 通常是该再删一些字，不是再加点东西。

### C. 图表/数据类 Charts & Tables（7 layouts · 96 次 = **23%**）

| Layout | 频次 | 视觉特征 | 使用 |
|---|---|---|---|
| **L02 Title+chart** | 35 | 标题 + 主图占 70% 面积 + 右侧 highlight 文字 | 单图论证 |
| L28 Title & subtitle, 1 column | 21 | 文字 + 视觉复合 | 图文并列 |
| L07 3 chart | 14 | 三个甜甜圈/柱状图横向并列 | 多维对比 |
| L22 3 chart - Black | 10 | L07 深色版 | 强调对比 |
| L21 2 chart | 6 | 双图横向 | 双维对比 |
| L19 Multi colors area chart | 5 | 多色面积/柱状叠加 | 时间序列 |
| L20 Radial donut | 5 | 径向甜甜圈 | 百分比 highlight |

### D. 结构化文字类 Structured Text（5 layouts · 36 次）

| Layout | 频次 | 视觉特征 | 使用 |
|---|---|---|---|
| **L14 Qualifications 2x2** | 14 | 深色块 + 巨大数字 + 说明 | dashboard 式数字看板 |
| L12 Text boxes (2×2) | 7 | 2×2 文本网格 | 矩阵论点 |
| L15 Title + 1 column long text | 6 | 整段长文字 | 文档级长文 |
| L03 Text and chart | 6 | 三栏文字对比 | 三方案对比 |
| L11 Outline | 3 | 左圆形 hero + 右纵列章节列表 | 目录页 |

### E. 图示/流程类 Diagrams（6 layouts · 19 次）

| Layout | 频次 | 视觉特征 | 使用 |
|---|---|---|---|
| L04 Spheres (Spotlight) | 4 | 圆球节点 + 连线 | 关系网络 |
| L13 Portfolio matrix | 4 | 2×2 矩阵 + 对角线 | 战略象限 |
| L26 Bus Diagram - Black | 4 | 总线/泳道图 | 流程框架 |
| L24 Icon chart - Black | 3 | 图标 + 文字横向 | 步骤流程 |
| L16 Flow table | 3 | 横向流程表 + 单列高亮 | 阶段对比 |
| L25 Spheres - Black | 1 | L04 深色版 | 深色关系图 |

### F. 章节分隔类 Section Dividers（4 layouts · 14 次）

| Layout | 频次 | 视觉特征 | 使用 |
|---|---|---|---|
| L18 Title Only - Black | 7 | 黑底白字章扉 | 节奏断点 |
| L16 Divider - Deloitte Green | 3 | `#86BC25` 满版 + 白字大标题 | 主品牌色章扉 |
| L23 Divider - Green Accent | 1 | `#43B02A` 满版 | 次品牌色章扉 |

### G. 特殊页 Special（4 layouts · 11 次）

| Layout | 频次 | 视觉特征 | 使用 |
|---|---|---|---|
| L05 Stacked bar + text | 8 | 左柱状右文字 highlight | 数据 + 论点 |
| L10 Highlight numbers | 2 | 01-06 大数字 + 说明 | 亮点统计 |
| L29 Iconography | 1 | 图标集索引 | 图标库 |
| L30 Grid slide | 0 | 纯网格辅助页 | 编辑参考 |

## 6. Components（基于 layouts 提炼）

### 卡片（默认）
```
背景：#FFFFFF
边框：1px solid #D0D0CE
圆角：0px（直角，咨询语言）
阴影：none
内边距：18px
```

### 关键发现卡（Insight Card）
```
背景：#FFFFFF
左边框：4px solid #86BC25（Deloitte Green）
右/上/下边框：none
圆角：0px
内边距：18px
顶部 H3 + 下方 Body
```

### 数据块（Stat Block · 来自 L10/L14）
```
顶部小标签：9pt UPPERCASE #53565A
中间数字：60-72pt Light #000000，单位用 24pt #86BC25
底部说明：12pt #53565A
左侧 4px 绿色短装饰线（可选）
```

### 章扉色块（来自 L16/L18/L23/L27）
```
满版色块：#86BC25 / #43B02A / #000000 / #1B365D
单行标题：白色 40-60pt Light
内容居左中（不是居中）
左下角小型 Deloitte logo
```

### CTA / 按钮
```
背景：#86BC25
文字：#000000 Medium
圆角：0px
内边距：10px 24px
```

### 标签
```
背景：#F4F4F4
文字：#53565A
圆角：0px
字号：9pt UPPERCASE Medium
内边距：3px 8px
```

### 表格
```
表头：#000000 背景，#FFFFFF 文字，11pt Medium
首列：12pt Medium #000000
数值列：右对齐，等宽数字（tabular nums）
分割线：水平 1px #D0D0CE，无垂直线
高亮行：#F4F4F4 底
```

### 图表配色优先级
1. `#86BC25` Deloitte Green（主）
2. `#0D8390` Teal（次）
3. `#007CB0` Blue（第三）
4. `#26890D` Deep Green（强化对比）
5. `#7F7F7F` Gray（辅助）

**禁用**：3D、立体、阴影、橙色（除状态/数据色外）

### 图标
- 线性 1.5px，颜色 `#53565A`
- 关键节点用 `#86BC25` 强调
- 不用插画风、不用 emoji

## 7. Interactions & Animations

PPTX：
- 仅用「淡入 0.2s」
- 章扉可用「擦除 0.5s 从下到上」
- 禁用所有装饰性动画（旋转、弹跳、3D 翻转）

HTML：
- 数字 odometer 滚动 0.8s
- 表格行 hover 加 `#F4F4F4` 底

## 8. Accessibility

- 12pt 正文为下限（咨询底线）
- 数据图表必须配数据标签（不依赖颜色）
- 涨跌用红/绿 + ↑↓ 箭头双编码
- 主文用 `#53565A` 而非 `#000000` 是有意为之 — 但和白底对比度仍 ≥ 9:1，符合 AAA

## 9. Usage Guidelines

### ✅ DO（来自 Timesaver 实证）
- **默认用 L08（Title & Subtitle）**，纠结时回到这个版式
- 标题位强制对齐 y=0.39"，副标题 y=0.79"，内容起点 y≥2.0"
- 12 列栅格严格对齐，不出格
- 关键数据用 60-72pt Light 独立成块
- 章扉用满版色块（绿/黑/深蓝），不要复杂图形
- 出处 9pt `#7F7F7F` 每页底部 y=7.38" 标注
- 摘要页用「Findings → Implications → Recommendations」三段式
- **正文颜色用 `#53565A`**，不要用纯黑

### ❌ DON'T（避雷清单）
- 不要圆角（直角才是咨询语言）
- 不要阴影、渐变、3D 图表
- 不要 emoji、插画风图标、卡通元素
- 标题不要用 Bold（用 Light/Medium）
- 不要把章扉做成喜庆色（红/橙/粉）
- 不要把所有页都填满 — **52% 的德勤页面只放标题+副标题**
- 不要超过 3 种 chart 颜色同时出现
- **绝对不要把不同 layout 的标题位置错开**（破坏翻页节奏）

## 10. Examples（基于真实 layouts）

### 封面页（参考 L01）
```
A4 横版白底（11.69" × 8.27"）。
右上角：Deloitte logo（右上 0.3" 边距，含 dot 标识）
左侧 1/2：绿色圆形装饰（#86BC25 圆，直径约 4"）+ 圆内人像/抽象图案
左下：Display 36-40pt Light #000000 标题 "Timesaver, Charts, tables, diagrams, icons and more"
左下下方：副标题 14pt Regular #53565A
右下：日期 9pt #7F7F7F
```

### Title & Subtitle 默认页（参考 L08，47% 用此版式）
```
白底 11.69" × 8.27"。
y=0.39" 起：标题 H2 22pt Medium #000000（左对齐 x=0.55"）
y=0.79" 起：副标题 H3 14pt Regular #53565A（最多 2 行）
y=2.02" 起：内容区（可空，可放一句话/一张小图）
y=7.38"：页脚分割线 1px #D0D0CE + 出处 9pt #7F7F7F
```

### Executive Summary 页（基于 L12 Text 2x2）
```
顶部 H2 "Executive Summary" 22pt Medium #000000。
副标题 14pt #53565A 一行。
2×2 网格，每格一个 Insight Card：
  - 左侧 4px #86BC25 短线
  - H3 16pt Medium 标题
  - Body 11pt #53565A 三行
顶部小标签「Finding 1 / 2 / 3 / 4」 9pt UPPERCASE #86BC25。
最底部出处 9pt #7F7F7F。
```

### 数据 dashboard 页（参考 L14 Qualifications 2x2）
```
H2 顶部 + 主体 2×2 黑色色块网格。
每个色块：
  - 背景 #000000（或 #46494A 灰）
  - 巨大数字 64pt Light #FFFFFF（左上）
  - 数字单位 24pt #86BC25 紧贴数字
  - 说明 12pt #FFFFFF（数字下方）
块间隔 0.15"。
最底部 #FFFFFF：出处 9pt #7F7F7F
```

### 章扉页（参考 L16 Divider Green）
```
满版 #86BC25 Deloitte Green 背景。
中央左对齐：白色 40-50pt Light 章节名（如 "Tables and structured text"）
最多两行。
左下：白色 Deloitte logo 14pt
其他无装饰。
```

### 单图论证页（参考 L02 Title+chart）
```
H2 顶部 22pt + 副标题 14pt（一行点出 chart 主结论）。
主图占据 y=2.0" 至 y=7.0" 的区域，宽度占 70%。
右侧 30% 留 highlight callout 文字（H3 + Body）。
图表配色：主 #86BC25，次 #0D8390，第三 #007CB0。
每个 bar/line 末尾标数值，X 轴隐去仅留 Y 轴标签。
最底部 "Source: ..." 9pt #7F7F7F。
```
