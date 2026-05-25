# Design Systems（品牌系统层）

> 反哺自 nexu-io/open-design 的 9 章节设计系统抽象。
> 目的：把"页面模式"和"品牌视觉语言"正交解耦，同一个内容骨架（封面/章节/内容/结束）可以套不同 Design System 输出。

## 目录

| 系统 | 显示名 | 类别 | 主色 | 适用 |
|---|---|---|---|---|
| `jiuzi-lihuo` | 九紫离火 | metaphysical-culture | `#9B30FF` | 国学文化 / 品牌故事 / 艺术创意（**默认**） |
| `tencent-blue` | 腾讯蓝官方版 | enterprise | `#0052D9` | 项目汇报 / 经营复盘 / 技术方案 |
| `mcd-editorial` | 麦当劳编辑风 | editorial | `#DA291C` | 品牌营销 / 用户研究 / 培训物料 |
| `deloitte-consulting` | 德勤咨询风 | consulting | `#86BC25` | 战略汇报 / 行业洞察 / 董事会 |

## 怎么选

**先问三个问题：**
1. **场景**：是工程/技术汇报？品牌/营销故事？还是战略/咨询交付？
2. **语气**：理性克制？暖色感性？严谨数据？
3. **观众**：内部技术同事？品牌团队？高管/客户？

**对照表：**

| 场景 | 默认选 | 备选 |
|---|---|---|
| 国学文化 / 品牌故事 / 艺术创意 / 个人品牌 | jiuzi-lihuo | tencent-blue |
| 项目复盘 / 技术方案 / 向上汇报 | tencent-blue | deloitte-consulting |
| 营销策划 / 用户故事 / 培训 | mcd-editorial | jiuzi-lihuo |
| 战略咨询 / 市场洞察 / 客户交付 | deloitte-consulting | tencent-blue |
| 发布会 / 产品故事 | jiuzi-lihuo | mcd-editorial |

## 怎么用

Agent 在生成 PPTX/HTML 时，应该：

1. **先选 Design System**：根据用户场景从 `manifest.json` 列表中匹配，给出 1 个推荐 + 1 个备选
2. **加载对应 DESIGN.md**：把该文件作为系统提示词的"视觉宪法"
3. **页面模式照旧**：复用 `references/content-page-patterns.md` 里的版式骨架（封面/章节/内容/结束）
4. **样式落到组件**：用 DESIGN.md 第 5 节的组件定义生成 PPT shape 或 HTML CSS
5. **Examples 直接抄**：DESIGN.md 第 9 节的 prompt 片段可以直接喂给生成模型

## 怎么扩展

新增一个 design system 的步骤：

```
design-systems/
└── your-system-id/
    ├── DESIGN.md          # 必须，按 _schema/DESIGN.md 9 章节填
    ├── manifest.json      # 必须，提供机器可读元数据
    ├── tokens.css         # 可选，CSS 变量（HTML 场景用）
    └── preview.png        # 可选，4 张代表页的拼图，1600x900
```

参考 `_schema/DESIGN.md` 的字段要求。

## 设计哲学（来自 open-design 反哺）

- **正交解耦**：内容骨架（Skill）× 视觉系统（Design System）= 输出，两者独立演进
- **机器可读**：manifest.json 让 Agent 能在不读全文的前提下做匹配
- **Prompt-First**：DESIGN.md 第 9 节的 Examples 是给 Agent 抄的，不是给人读的
- **本地优先**：所有 design system 都是本地 Markdown，无云端依赖
