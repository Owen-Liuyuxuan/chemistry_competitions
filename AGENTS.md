# 维护化学竞赛资料库

从 [README](README.md) 进入题库。跨设备恢复和发布步骤见[部署说明](notes/DEPLOYMENT.md)，补充题目、答案和评分资料见[维护说明](CONTRIBUTING.md)。

修订学生讲义时，在 `catalog/teaching/guide/` 逐题整合初次复核与后续订正，按[讲义规范](notes/TEACHING_STYLE_GUIDE.md) 写清每个小问的判据与结论。原件、切片及其指纹关联已冻结的盲解、复核和补充记录。新评分资料通过追加复核纳入；新的盲解由未接触参考答案的解题者完成。

在仓库根目录运行 `python scripts/teaching_progress.py` 查看各卷覆盖。提交前运行 `python scripts/audit_guides.py --require-complete`、`python scripts/build_site.py`、`python scripts/verify.py` 和 `node --check web/app.js`。

从最新 `main` 创建工作分支。将可复用的材料提交并推送到 GitHub，再切换设备。`output/` 保存本地草稿和报告，`dist/` 与 `sites/` 存放构建结果和 Sites 同步副本。
