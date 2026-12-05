# 接续化学竞赛资料库

先读 `README.md`、`notes/DEPLOYMENT.md` 和 `CONTRIBUTING.md`。用 `python scripts/teaching_progress.py` 与 `python scripts/audit_guides.py` 检查实际进度，不从旧对话或文件数推断覆盖。

学生讲义位于 `catalog/teaching/guide/*.json`，规范见 `notes/TEACHING_STYLE_GUIDE.md`。逐题整合 `followup`、`review` 的订正后编写连贯解法。覆盖各小问，保留原件不足和未解限制。不要用模板替换关键词冒充逐题分析。

`catalog/teaching/blind/`、`review/`、`followup/` 是已冻结历史。仅修订讲义时不重写这些记录，也不更改其引用的原件、切片和哈希。新得答案按维护说明追加复核。重做盲解须由未看过答案的代理执行，不能将阅读参考后的推导标为盲解。

提交前运行构建、`scripts/verify.py`、讲义检查和 `node --check web/app.js`。`--require-complete` 只有所有806题均有讲义且格式检查通过时才通过；不能删题或填充占位文本使其通过。

`main` 是 GitHub Pages 生产来源。本轮806题修订在 PR #1 分支 `feat/teaching-audit-and-guide-pilot` 追加。接续前先核对 PR 状态：尚未合并时跟踪原分支；已经合并时从最新 `main` 新建 `codex/` 分支开展后续工作，不把新工作追加到已关闭的 PR。部署按用户当前授权执行。切换环境前提交推送可复用材料；`output/`、`dist/`、`sites/` 均被忽略，不能作为唯一交接载体。
