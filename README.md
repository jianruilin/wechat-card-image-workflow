# wechat-card-image-workflow

一个专注生成微信公众号知识贴图的 Codex Skill。

它只负责把主题、链接、PDF、笔记或长资料整理成：贴图阅读主线、逐张图内短文案、版式结构、视觉元素和图像生成提示词。

## 1. 安装

推荐安装到当前项目中，让这个项目里的 Codex 自动使用：

```bash
mkdir -p .agents/skills
git clone <your-repo-url> .agents/skills/wechat-card-image-workflow
```

如果你是下载 ZIP 包，解压后把整个 `wechat-card-image-workflow` 文件夹复制到：

```text
.agents/skills/wechat-card-image-workflow
```

也可以安装到个人目录，让所有 Codex 项目都能使用：

macOS / Linux：

```bash
mkdir -p "$HOME/.agents/skills"
git clone <your-repo-url> "$HOME/.agents/skills/wechat-card-image-workflow"
```

Windows PowerShell：

```powershell
New-Item -ItemType Directory -Force "$HOME\.agents\skills"
git clone <your-repo-url> "$HOME\.agents\skills\wechat-card-image-workflow"
```

安装后重启 Codex。

## 2. 使用

在 Codex 中直接点名这个 Skill：

```text
$wechat-card-image-workflow 阅读 docs/source.md，生成一套 9 张微信公众号知识贴图方案。
```

也可以这样写：

```text
$wechat-card-image-workflow 把这篇资料拆成 6 张公众号知识贴图。
要求每张图只讲一个核心观点，图内文字尽量短，并给出每张图的出图提示词。
```

处理链接或资料时：

```text
$wechat-card-image-workflow 先阅读我提供的链接和笔记，再生成 9 张公众号知识贴图。
只输出贴图方案、图内短文案、版式结构、视觉元素和出图提示词。
```

检查已有贴图时：

```text
$wechat-card-image-workflow 检查 images/ 里的这组贴图是否符合规范。
重点看风格是否统一、文字是否过多、每张图是否只讲一个认知锚点。
```

## 3. 推荐输入方式

你可以给 Codex：

- 一个主题；
- 一篇 Markdown 笔记；
- 一个 PDF；
- 一组网页链接；
- 一段长文本资料；
- 已生成的贴图文件夹。

资料越完整，生成的贴图主线越稳定。

## 4. 推荐输出要求

可以在提示词里明确要求：

```text
输出内容包括：
1. 贴图阅读主线；
2. 系列视觉设定；
3. 每张图的认知锚点；
4. 每张图的图内短文案；
5. 每张图的版式结构；
6. 每张图的视觉元素；
7. 每张图的图像生成提示词；
8. 生成前检查清单。
```

## 5. 默认视觉风格

默认生成方向：

- 竖版 4:5；
- 暖米白纸感；
- 深海军蓝 + 铜棕色；
- 学术编辑风；
- 强留白、细线、角标、编号、点阵、线性图标；
- 超大中文主文案 + 少量辅助标注；
- 少字、清晰、克制、统一。

## 6. 注意事项

这个 Skill 不负责：

- 起公众号标题；
- 写公众号正文；
- 写完整文章；
- 做发布排期；
- 做泛用营销文案。

它只负责公众号知识贴图相关内容。

## 7. 没有生效怎么办

按顺序检查：

1. 是否已重启 Codex；
2. 是否把整个 `wechat-card-image-workflow` 文件夹放到了 `.agents/skills/` 或 `$HOME/.agents/skills/`；
3. 文件夹里是否有 `SKILL.md`；
4. 是否使用了 `$wechat-card-image-workflow` 显式调用；
5. 是否在 `~/.codex/config.toml` 里禁用了该 Skill。

## 8. 本地校验

提交前可以运行：

```bash
python scripts/validate_cards.py tests/sample_cards.json
python scripts/check_forbidden_scope.py
```

## License

MIT License. See [LICENSE](LICENSE).
