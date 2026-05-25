# 机器猪猪pptx 质检清单

> 目标：把“能生成”升级为“可交付”。PPTX 生成后必须至少通过基础文本检查和一次视觉复核。

## 1. 必做检查

### 1.1 文件检查

- 输出文件必须是新文件，不覆盖原模板。
- 文件大小不能明显异常；若只有几十 KB，通常说明打包失败或内容缺失。
- 页数应与页级大纲一致。

### 1.2 文本检查

使用 skill 内置脚本：

```bash
python3 "/absolute/path/to/jiqizhuzhu-pptx/scripts/qa_deck.py" \
  "/absolute/path/to/output.pptx" \
  --report "/absolute/path/to/output-qa-report.md" \
  --warn-only
```

检查重点：

- 是否有空白页或文本过少页。
- 是否残留 `xxxx`、`lorem ipsum`、`click to add`、`请输入`、`待补充`、`占位符` 等模板文本。
- 页标题是否过长；正式汇报标题建议控制在 30 个中文字符以内。
- 每页是否都能从文本快照中看出一个明确判断。

### 1.3 视觉检查

文本检查只能发现“内容层”的问题，不能替代视觉检查。必须再做一次缩略图或 PDF/JPG 检查：

- 是否有文本溢出、遮挡、挤压。
- 标题、正文、图表是否对齐。
- 是否有模板残留说明文字，尤其是 Slide 6 类型页。
- 是否出现过密信息；过密时优先拆页，不要硬缩字号。
- 是否混入非腾讯蓝或低质感杂色。

## 2. Slide 6 特别规则

Slide 6 的部分文字可能无法被文本 inventory 完整捕获。自动替换场景下：

- 不把 Slide 6 作为首选内容页。
- 如确实使用，必须人工打开检查色块和规则说明区域。
- 如发现模板残留，优先换页型或改为模板派生重构。

## 3. 一键冒烟验证

修改 skill 后，用以下命令生成测试 deck 并跑基础 QA：

```bash
python3 "/absolute/path/to/jiqizhuzhu-pptx/scripts/smoke_test.py" \
  --output "/absolute/path/to/jiqizhuzhu-pptx-smoke.pptx" \
  --report "/absolute/path/to/jiqizhuzhu-pptx-smoke-qa-report.md"
```

默认 mapping：`0,1,2,4,8,9,12`。

## 4. 通过标准

可对用户宣称“完成”的最低标准：

1. 文件存在且可打开。
2. 页数符合预期。
3. 基础文本 QA 报告已生成。
4. 无明显占位符残留；如有，已说明并修复或标记为人工复核项。
5. 视觉预览至少检查一轮。

## 5. 交付说明模板

交付时简要说明：

- 本次选择 HTML 还是 PPTX，为什么。
- 输出文件路径。
- 是否经过基础 QA。
- 如存在模板限制或人工复核点，直接说明，不要假装自动化已完全覆盖。
