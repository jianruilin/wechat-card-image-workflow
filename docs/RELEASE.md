# Release Checklist

发布前检查：

1. 更新 `SKILL.md` 里的版本号。
2. 更新 `CHANGELOG.md`，只记录公开发布后的变更。
3. 运行：

```bash
python scripts/validate_cards.py tests/sample_cards.json
python scripts/check_forbidden_scope.py
```

4. 检查 README 是否仍然准确。
5. 确认没有把生成范围扩大到图片以外的内容生产任务。
6. 打 tag：`vX.Y.Z`。
7. 发布 release 包。
