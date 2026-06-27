# Contributing

感谢你准备改进这个 Skill。这个项目的边界非常明确：**只服务微信公众号知识贴图生成**。

## Scope

可以贡献：

- 更稳定的贴图拆解流程
- 更好的图内文案规则
- 更清晰的版式结构库
- 更可靠的出图提示词模板
- 更严格的 QA 检查
- 示例输入、示例输出、测试样例

不要贡献：

- 非图片内容模块
- 长文本内容模块
- 与贴图无关的营销运营模块

## Development

运行基础检查：

```bash
python scripts/validate_cards.py tests/sample_cards.json
python scripts/check_forbidden_scope.py
```

## Pull Request Checklist

提交 PR 前请确认：

- [ ] 没有扩大 Skill 边界
- [ ] 没有加入图片以外的内容生产能力
- [ ] 每张图仍然遵守“一图一认知锚点”
- [ ] 文案规则保持短句、少字、可读
- [ ] 风格锁定没有被改成泛化设计模板
- [ ] 示例和测试可以通过本地脚本检查

## Style Guide

- 中文说明优先，必要术语可以保留英文。
- 规则要具体，不写空泛价值口号。
- 新增规则尽量能转化为检查项。
- Prompt 模板要可复制、可执行、可迭代。
