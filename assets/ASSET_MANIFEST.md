# Assets Manifest

## Primary Asset

- `tencent-template-base.pptx`
  - 来源：用户提供的腾讯 16:9 单色模板
  - 作用：作为 `机器猪猪pptx` 的默认模板母体
  - 使用方式：通过 `scripts/build_working_deck.py` 或 `pptx` 的 `rearrange.py` 复制选定页型

## Usage Notes

- 不直接覆写该模板文件
- 生成新文件时始终先复制出 working deck
- 页型选择请参考 `references/template-analysis.md`
- Prompt 组合方式请参考 `references/prompt-playbook.md`
