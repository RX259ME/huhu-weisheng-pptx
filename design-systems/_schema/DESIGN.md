# Design System Schema (jiqizhuzhu-pptx)

> 反哺自 nexu-io/open-design 的 9 章节抽象，本地化为"企业演示交付"场景。
> 每个 design system 子目录都必须按本 schema 写 `DESIGN.md`，可选附 `tokens.css`、`manifest.json`、`preview.png`。

## 1. Visual Theme & Atmosphere（视觉主题与氛围）

一句话定义这套系统的灵魂——**它是什么、不是什么**。
- 关键词：3-5 个，例如「理性 / 工程感 / 后台」
- 反义词：明确不要的方向，例如「不要花哨、不要拟物、不要彩虹色」
- 适用场景：列举 3-5 个典型用例

## 2. Color Palette（调色板）

### 主色（Brand）
| 名称 | Hex | RGB | 用途 |
|---|---|---|---|

### 中性色（Neutral）
| 名称 | Hex | 用途 |
|---|---|---|

### 状态色（Status）
| 名称 | Hex | 用途（成功/警告/错误/信息）|
|---|---|---|

### 背景与表面（Surface）
| 名称 | Hex | 用途（页面/卡片/弹层）|
|---|---|---|

**禁色**：明确列出在本系统中不应出现的颜色及理由。

## 3. Typography（排版）

| 角色 | 字体族 | 字号 | 字重 | 行高 | 字间距 | 用途 |
|---|---|---|---|---|---|---|
| Display | | | | | | 封面/章节大标题 |
| H1 | | | | | | 章节标题 |
| H2 | | | | | | 页面主标题 |
| H3 | | | | | | 小节标题 |
| Body | | | | | | 正文 |
| Caption | | | | | | 注释/出处 |
| Label | | | | | | 标签/按钮 |

**OpenType / 字体特性**：列出需要启用的特性（如 `tnum`、`ss01`）。
**中英混排规则**：标题中英混排时的字间距、对齐策略。

## 4. Spacing & Layout（间距与布局）

- **基础单位**：例如 8px（PPT 场景按 0.5cm/1cm 网格）
- **间距阶梯**：4 / 8 / 16 / 24 / 32 / 48 / 64
- **页面安全区**：上下左右留白下限
- **栅格**：12 列 / 6 列 / 自由
- **常用版式**：左文右图 / 三栏卡片 / 全屏图 / 表格主导

## 5. Components（组件样式）

每个组件需给出**完整可复制的样式定义**，让 Agent 直接落到 PPTX shape 或 HTML CSS。

### 卡片（Card）
- 背景 / 边框 / 圆角 / 阴影 / 内边距

### 按钮 / CTA
- 主按钮 / 次按钮 / 幽灵按钮：背景、文字、圆角、内边距

### 标签 / Pill
- 背景、文字、圆角、字号

### 表格（Table）
- 表头背景、斑马纹、边框、对齐

### 图标处理
- 单色 / 双色 / 描边粗细

### 图表配色（Chart）
- 主序列、次序列、对比色（按"涨红跌绿"中国惯例标注）

## 6. Interactions & Animations（交互与动效）

PPT 场景以**进入/退出动效**为主：
- 推荐使用：例如「淡入 0.3s ease-out」
- 禁用：例如「不要弹跳、不要旋转」

HTML 场景：
- 悬停（hover）反馈
- 滚动（scroll）触发动画

## 7. Accessibility（无障碍）

- 文本对比度最低值（WCAG AA = 4.5:1）
- 色盲安全配色对（红绿色盲场景下用形状+颜色双编码）
- 字号下限（PPT 正文 ≥ 18pt）

## 8. Usage Guidelines（应做与不应做）

### ✅ DO
- 至少 5 条具体可执行的"应做"

### ❌ DON'T
- 至少 5 条具体可执行的"不应做"

## 9. Examples（示例）

至少给出 3 段**Agent 可直接照抄**的 prompt 片段：

### 封面页 prompt
```
（具体描述：背景色、标题字号、副标题位置、装饰元素）
```

### 内容页 prompt（左文右图）
```
```

### 章节过渡页 prompt
```
```

---

## manifest.json（同目录可选）

```json
{
  "id": "design-system-id",
  "name": "中文显示名",
  "category": "enterprise|editorial|consulting|playful",
  "tone": ["理性", "克制"],
  "use_cases": ["项目汇报", "经营分析"],
  "best_for": "PPTX|HTML|both",
  "preview": "preview.png"
}
```
